from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User
from apps.catalog.models import Category, Product
from apps.inventory.models import Inventory
from .models import Cart, CartItem, FavoriteItem, FavoriteList
from .services import (
    add_to_cart,
    get_cart_totals,
    merge_guest_cart,
    merge_guest_favorites,
    toggle_favorite,
    update_cart_item,
)


class CartModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Laptops", slug="laptops")
        self.product = Product.objects.create(
            name="Latitude 5420",
            slug="dell-latitude-5420",
            brand="Dell",
            category=self.category,
            price="34999.00",
            condition=Product.Condition.LIKE_NEW,
        )
        Inventory.objects.create(product=self.product, quantity=5)

    def test_logged_in_cart_support(self):
        user = User.objects.create_user(
            email="cart.customer@example.com",
            password="StrongPass!123",
        )
        cart = Cart.objects.create(user=user)

        self.assertEqual(cart.user, user)
        self.assertIsNone(cart.session_key)

    def test_guest_cart_support(self):
        cart = Cart.objects.create(session_key="guest-session-key")

        self.assertIsNone(cart.user)
        self.assertEqual(cart.session_key, "guest-session-key")

    def test_cart_item_unique_constraint(self):
        cart = Cart.objects.create(session_key="guest-unique")
        CartItem.objects.create(cart=cart, product=self.product, quantity=1)

        with self.assertRaises(Exception):
            CartItem.objects.create(cart=cart, product=self.product, quantity=2)

    def test_add_update_and_totals(self):
        cart = Cart.objects.create(session_key="guest-totals")
        item = add_to_cart(cart, self.product, quantity=2)
        update_cart_item(item, 3)
        totals = get_cart_totals(cart)

        self.assertEqual(item.quantity, 3)
        self.assertEqual(totals["item_count"], 3)
        self.assertEqual(totals["subtotal"], Decimal("34999.00") * 3)
        self.assertEqual(totals["shipping"], 0)


class GuestMergeTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Mouse", slug="mouse")
        self.product = Product.objects.create(
            name="MX Master 3S",
            slug="logitech-mx-master-3s",
            brand="Logitech",
            category=self.category,
            price="4499.00",
            condition=Product.Condition.LIKE_NEW,
        )
        Inventory.objects.create(product=self.product, quantity=5)
        self.user = User.objects.create_user(
            email="merge.customer@example.com",
            password="StrongPass!123",
        )

    def test_guest_cart_merges_after_login(self):
        guest_cart = Cart.objects.create(session_key="guest-merging")
        CartItem.objects.create(cart=guest_cart, product=self.product, quantity=2)

        class Session:
            session_key = "guest-merging"

        class Request:
            session = Session()

        request = Request()
        customer_cart = merge_guest_cart(
            request,
            self.user,
            guest_session_key="guest-merging",
        )

        self.assertEqual(customer_cart.user, self.user)
        self.assertEqual(customer_cart.items.get().quantity, 2)
        self.assertFalse(Cart.objects.filter(session_key="guest-merging").exists())


class CartViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Laptops", slug="laptops")
        self.product = Product.objects.create(
            name="Latitude 5420",
            slug="dell-latitude-5420",
            brand="Dell",
            category=self.category,
            price="34999.00",
            condition=Product.Condition.LIKE_NEW,
        )
        Inventory.objects.create(product=self.product, quantity=5)

    def test_guest_cart_page(self):
        response = self.client.get(reverse("cart:cart_page"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your bag")
        self.assertContains(response, "Continue shopping")

    def test_add_update_remove_guest_cart(self):
        add_response = self.client.post(
            reverse("cart:add_product", args=[self.product.slug]),
            {"quantity": "2", "next": reverse("cart:cart_page")},
        )
        self.assertRedirects(
            add_response,
            reverse("cart:cart_page"),
            fetch_redirect_response=False,
        )
        cart = Cart.objects.get(session_key=self.client.session.session_key)
        item = cart.items.get(product=self.product)
        self.assertEqual(item.quantity, 2)

        update_response = self.client.post(
            reverse("cart:update_item", args=[item.pk]),
            {"quantity": "3"},
        )
        self.assertRedirects(
            update_response,
            reverse("cart:cart_page"),
            fetch_redirect_response=False,
        )
        item.refresh_from_db()
        self.assertEqual(item.quantity, 3)

        remove_response = self.client.post(
            reverse("cart:remove_item", args=[item.pk])
        )
        self.assertRedirects(
            remove_response,
            reverse("cart:cart_page"),
            fetch_redirect_response=False,
        )
        self.assertFalse(CartItem.objects.filter(pk=item.pk).exists())

    def test_add_rejects_quantity_above_inventory(self):
        response = self.client.post(
            reverse("cart:add_product", args=[self.product.slug]),
            {"quantity": "6", "next": reverse("cart:cart_page")},
        )

        self.assertRedirects(
            response,
            reverse("cart:cart_page"),
            fetch_redirect_response=False,
        )
        self.assertFalse(CartItem.objects.exists())


class FavoriteTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Laptops", slug="laptops")
        self.product = Product.objects.create(
            name="Latitude 5420",
            slug="dell-latitude-5420",
            brand="Dell",
            category=self.category,
            price="34999.00",
            condition=Product.Condition.LIKE_NEW,
        )
        self.user = User.objects.create_user(
            email="favorite.customer@example.com",
            password="StrongPass!123",
        )

    def test_toggle_favorite_guest(self):
        class Session:
            session_key = "guest-favorite"

        class Request:
            session = Session()
            user = type("Anonymous", (), {"is_authenticated": False})()

        request = Request()
        self.assertTrue(toggle_favorite(request, self.product))
        self.assertFalse(toggle_favorite(request, self.product))
        self.assertFalse(FavoriteItem.objects.exists())

    def test_guest_favorites_merge_after_login(self):
        guest_list = FavoriteList.objects.create(session_key="guest-favorite-merge")
        FavoriteItem.objects.create(
            favorite_list=guest_list,
            product=self.product,
        )

        class Session:
            session_key = "guest-favorite-merge"

        class Request:
            session = Session()

        customer_list = merge_guest_favorites(
            Request(),
            self.user,
            guest_session_key="guest-favorite-merge",
        )
        self.assertEqual(customer_list.user, self.user)
        self.assertTrue(
            FavoriteItem.objects.filter(
                favorite_list=customer_list,
                product=self.product,
            ).exists()
        )
        self.assertFalse(
            FavoriteList.objects.filter(session_key="guest-favorite-merge").exists()
        )

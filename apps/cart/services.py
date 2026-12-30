from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.inventory.models import Inventory

from .models import Cart, CartItem, FavoriteItem, FavoriteList


def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return cart

    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    cart, _ = Cart.objects.get_or_create(session_key=session_key)
    return cart


def get_or_create_favorite_list(request):
    if request.user.is_authenticated:
        favorite_list, _ = FavoriteList.objects.get_or_create(user=request.user)
        return favorite_list

    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    favorite_list, _ = FavoriteList.objects.get_or_create(session_key=session_key)
    return favorite_list


def get_cart_totals(cart):
    items = cart.items.select_related("product")
    subtotal = sum(
        (item.product.price * item.quantity for item in items),
        Decimal("0"),
    )
    shipping = Decimal("0") if subtotal == 0 or subtotal >= Decimal("2500") else Decimal("99")
    shipping_remaining = (
        Decimal("0")
        if subtotal >= Decimal("2500")
        else Decimal("2500") - subtotal
    )
    return {
        "item_count": sum(item.quantity for item in items),
        "subtotal": subtotal,
        "shipping": shipping,
        "total": subtotal + shipping,
        "shipping_remaining": shipping_remaining,
    }


@transaction.atomic
def add_to_cart(cart, product, quantity=1):
    if quantity < 1:
        raise ValidationError("Quantity must be at least one.")

    inventory = Inventory.objects.select_for_update().select_related("product").get(
        product=product
    )
    item, created = CartItem.objects.select_for_update().get_or_create(
        cart=cart,
        product=product,
        defaults={"quantity": quantity},
    )
    new_quantity = quantity if created else item.quantity + quantity

    if new_quantity > inventory.quantity:
        raise ValidationError(
            f"Only {inventory.quantity} unit(s) of this product are available."
        )

    if not created:
        item.quantity = new_quantity
        item.save(update_fields=("quantity", "updated_at"))
    return item


@transaction.atomic
def update_cart_item(item, quantity):
    if quantity < 1:
        raise ValidationError("Quantity must be at least one.")

    inventory = Inventory.objects.select_for_update().get(product=item.product)
    if quantity > inventory.quantity:
        raise ValidationError(
            f"Only {inventory.quantity} unit(s) of this product are available."
        )

    item.quantity = quantity
    item.save(update_fields=("quantity", "updated_at"))
    return item


def remove_cart_item(item):
    item.delete()


@transaction.atomic
def merge_guest_cart(request, user, guest_session_key=None):
    guest_cart = None
    session_key = guest_session_key or request.session.session_key
    if session_key:
        guest_cart = Cart.objects.filter(session_key=session_key).first()

    customer_cart, _ = Cart.objects.get_or_create(user=user)
    if not guest_cart or guest_cart.pk == customer_cart.pk:
        return customer_cart



    for guest_item in guest_cart.items.select_related("product"):
        inventory = Inventory.objects.select_for_update().get(
            product=guest_item.product
        )
        item, created = CartItem.objects.get_or_create(
            cart=customer_cart,
            product=guest_item.product,
            defaults={"quantity": guest_item.quantity},
        )
        if not created:
            item.quantity += guest_item.quantity
        item.quantity = min(item.quantity, inventory.quantity)
        if item.quantity > 0:
            item.save(update_fields=("quantity", "updated_at"))
        else:
            item.delete()

    guest_cart.delete()
    return customer_cart


@transaction.atomic
def toggle_favorite(request, product):
    favorite_list = get_or_create_favorite_list(request)
    item = FavoriteItem.objects.filter(
        favorite_list=favorite_list,
        product=product,
    ).first()
    if item:
        item.delete()
        return False
    FavoriteItem.objects.create(
        favorite_list=favorite_list,
        product=product,
    )
    return True


@transaction.atomic
def merge_guest_favorites(request, user, guest_session_key=None):
    session_key = guest_session_key or request.session.session_key
    guest_list = (
        FavoriteList.objects.filter(session_key=session_key).first()
        if session_key
        else None
    )
    user_list, _ = FavoriteList.objects.get_or_create(user=user)
    if not guest_list or guest_list.pk == user_list.pk:
        return user_list

    for guest_item in guest_list.items.select_related("product"):
        FavoriteItem.objects.get_or_create(
            favorite_list=user_list,
            product=guest_item.product,
        )
    guest_list.delete()
    return user_list

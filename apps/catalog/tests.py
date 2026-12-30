from django.test import TestCase
from django.urls import reverse

from .models import Category, Product, ProductSpecification


class CatalogModelTests(TestCase):
    def test_category_supports_parent_subcategory(self):
        computers = Category.objects.create(name="Computers", slug="computers")
        laptops = Category.objects.create(
            name="Laptops",
            slug="laptops",
            parent=computers,
        )

        self.assertEqual(laptops.parent, computers)
        self.assertTrue(computers.subcategories.filter(pk=laptops.pk).exists())

    def test_product_condition_and_specification(self):
        category = Category.objects.create(name="Laptops", slug="laptops")
        product = Product.objects.create(
            name="Latitude 5420",
            slug="dell-latitude-5420",
            brand="Dell",
            category=category,
            price="34999.00",
            condition=Product.Condition.LIKE_NEW,
            condition_notes="Excellent condition.",
            visible_defects="Minor keyboard shine.",
            warranty_months=6,
            warranty_details="Six-month demo warranty.",
        )
        specification = ProductSpecification.objects.create(
            product=product,
            name="Processor",
            value="Intel Core i5",
        )

        self.assertEqual(product.get_condition_display(), "Like New")
        self.assertEqual(product.warranty_label, "6-month warranty")
        self.assertEqual(specification.value, "Intel Core i5")
        self.assertTrue(product.specifications.filter(pk=specification.pk).exists())


class CatalogViewTests(TestCase):
    def setUp(self):
        self.computers = Category.objects.create(
            name="Computers",
            slug="computers",
        )
        self.laptops = Category.objects.create(
            name="Laptops",
            slug="laptops",
            parent=self.computers,
        )
        self.monitors = Category.objects.create(
            name="Monitors",
            slug="monitors",
        )
        self.dell = Product.objects.create(
            name="Latitude 5420",
            slug="dell-latitude-5420",
            brand="Dell",
            category=self.laptops,
            description="Business laptop",
            price="34999.00",
            reference_price="78000.00",
            condition=Product.Condition.LIKE_NEW,
            warranty_months=6,
        )
        self.hp = Product.objects.create(
            name="EliteBook 840 G8",
            slug="hp-elitebook-840-g8",
            brand="HP",
            category=self.laptops,
            description="Refurbished business laptop",
            price="32499.00",
            condition=Product.Condition.GOOD,
            warranty_months=3,
        )
        self.monitor = Product.objects.create(
            name="UltraSharp U2720Q",
            slug="dell-ultrasharp-u2720q",
            brand="Dell",
            category=self.monitors,
            description="27-inch 4K monitor",
            price="18499.00",
            condition=Product.Condition.LIKE_NEW,
            warranty_months=6,
        )

    def test_product_list_search(self):
        response = self.client.get(
            reverse("catalog:product_list"),
            {"q": "EliteBook"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["products"]), [self.hp])

    def test_product_list_parent_category_filter(self):
        response = self.client.get(
            reverse("catalog:product_list"),
            {"category": "computers"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            set(response.context["products"]),
            {self.dell, self.hp},
        )

    def test_product_list_price_sort(self):
        response = self.client.get(
            reverse("catalog:product_list"),
            {"sort": "price-low"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context["products"]),
            [self.monitor, self.hp, self.dell],
        )

    def test_product_detail(self):
        response = self.client.get(
            reverse("catalog:product_detail", args=[self.dell.slug])
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["product"], self.dell)
        self.assertContains(response, "Latitude 5420")
        self.assertContains(response, "Like New")
        self.assertContains(response, "Inventory setup pending")

    def test_inactive_product_is_not_visible(self):
        self.dell.is_active = False
        self.dell.save()
        response = self.client.get(
            reverse("catalog:product_detail", args=[self.dell.slug])
        )

        self.assertEqual(response.status_code, 404)

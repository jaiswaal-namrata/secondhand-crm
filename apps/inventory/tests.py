from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.catalog.models import Category, Product
from apps.accounts.models import User
from .models import Inventory, InventoryMovement
from .services import adjust_inventory, ensure_inventory


class InventoryModelTests(TestCase):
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

    def test_inventory_is_one_to_one_with_product(self):
        inventory = ensure_inventory(self.product, quantity=4)

        self.assertEqual(self.product.inventory, inventory)
        self.assertTrue(inventory.is_available)
        self.assertFalse(inventory.is_low_stock)

    def test_adjust_inventory_records_movement(self):
        inventory = ensure_inventory(self.product, quantity=5)
        staff = User.objects.create_user(
            email="inventory.staff@example.com",
            password="StrongPass!123",
            role=User.Role.STAFF,
        )

        adjust_inventory(
            inventory,
            quantity_change=-2,
            reason=InventoryMovement.Reason.SALE,
            created_by=staff,
            reference="ORDER-100",
        )

        inventory.refresh_from_db()
        movement = inventory.movements.get()
        self.assertEqual(inventory.quantity, 3)
        self.assertEqual(movement.quantity_before, 5)
        self.assertEqual(movement.quantity_change, -2)
        self.assertEqual(movement.quantity_after, 3)
        self.assertEqual(movement.created_by, staff)

    def test_negative_stock_is_rejected(self):
        inventory = ensure_inventory(self.product, quantity=1)

        with self.assertRaises(ValidationError):
            adjust_inventory(
                inventory,
                quantity_change=-2,
                reason=InventoryMovement.Reason.SALE,
            )

        inventory.refresh_from_db()
        self.assertEqual(inventory.quantity, 1)
        self.assertEqual(inventory.movements.count(), 0)

    def test_low_stock_property(self):
        inventory = ensure_inventory(
            self.product,
            quantity=2,
            low_stock_threshold=2,
        )

        self.assertTrue(inventory.is_low_stock)
        self.assertTrue(inventory.is_available)

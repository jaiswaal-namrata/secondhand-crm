from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from apps.catalog.models import Product


class Inventory(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.PROTECT,
        related_name="inventory",
    )
    quantity = models.PositiveIntegerField(default=0)
    low_stock_threshold = models.PositiveIntegerField(default=2)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "inventories"

    def __str__(self):
        return f"{self.product.name}: {self.quantity} in stock"

    @property
    def is_available(self):
        return self.quantity > 0

    @property
    def is_low_stock(self):
        return self.quantity <= self.low_stock_threshold


class InventoryMovement(models.Model):
    class Reason(models.TextChoices):
        PURCHASE = "purchase", "Purchase"
        SALE = "sale", "Sale"
        RETURN = "return", "Return"
        ADJUSTMENT = "adjustment", "Adjustment"
        DAMAGED = "damaged", "Damaged"
        CORRECTION = "correction", "Correction"

    inventory = models.ForeignKey(
        Inventory,
        on_delete=models.PROTECT,
        related_name="movements",
    )
    quantity_before = models.PositiveIntegerField()
    quantity_change = models.IntegerField()
    quantity_after = models.PositiveIntegerField()
    reason = models.CharField(max_length=20, choices=Reason.choices)
    reference = models.CharField(max_length=120, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="inventory_movements",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at", "-id")

    def __str__(self):
        return f"{self.inventory.product.name}: {self.quantity_change:+d}"

    def clean(self):
        if self.quantity_change == 0:
            raise ValidationError("Quantity change cannot be zero.")
        expected_after = self.quantity_before + self.quantity_change
        if expected_after < 0:
            raise ValidationError("Quantity cannot become negative.")
        if self.quantity_after != expected_after:
            raise ValidationError(
                "Quantity after must equal quantity before plus quantity change."
            )

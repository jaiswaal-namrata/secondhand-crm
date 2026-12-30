from django.core.exceptions import ValidationError
from django.db import transaction

from .models import Inventory, InventoryMovement


@transaction.atomic
def adjust_inventory(inventory, quantity_change, reason, created_by=None, reference=""):
    if quantity_change == 0:
        raise ValidationError("Quantity change cannot be zero.")

    inventory = Inventory.objects.select_for_update().get(pk=inventory.pk)
    quantity_before = inventory.quantity
    quantity_after = quantity_before + quantity_change

    if quantity_after < 0:
        raise ValidationError("Quantity cannot become negative.")

    inventory.quantity = quantity_after
    inventory.save(update_fields=("quantity", "updated_at"))
    InventoryMovement.objects.create(
        inventory=inventory,
        quantity_before=quantity_before,
        quantity_change=quantity_change,
        quantity_after=quantity_after,
        reason=reason,
        reference=reference,
        created_by=created_by,
    )
    return inventory


def ensure_inventory(product, quantity=0, low_stock_threshold=2):
    inventory, _ = Inventory.objects.get_or_create(
        product=product,
        defaults={
            "quantity": quantity,
            "low_stock_threshold": low_stock_threshold,
        },
    )
    return inventory

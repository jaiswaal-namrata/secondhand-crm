from django.contrib import admin

from .models import Inventory, InventoryMovement


class InventoryMovementInline(admin.TabularInline):
    model = InventoryMovement
    extra = 0
    can_delete = False
    readonly_fields = (
        "quantity_before",
        "quantity_change",
        "quantity_after",
        "reason",
        "reference",
        "created_by",
        "created_at",
    )


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = (
        "product",
        "quantity",
        "low_stock_threshold",
        "is_available",
        "is_low_stock",
        "updated_at",
    )
    list_filter = ("updated_at",)
    search_fields = ("product__name", "product__brand")
    inlines = (InventoryMovementInline,)


@admin.register(InventoryMovement)
class InventoryMovementAdmin(admin.ModelAdmin):
    list_display = (
        "inventory",
        "quantity_before",
        "quantity_change",
        "quantity_after",
        "reason",
        "created_by",
        "created_at",
    )
    list_filter = ("reason", "created_at")
    search_fields = (
        "inventory__product__name",
        "reference",
        "created_by__email",
    )
    readonly_fields = (
        "quantity_before",
        "quantity_change",
        "quantity_after",
        "created_at",
    )

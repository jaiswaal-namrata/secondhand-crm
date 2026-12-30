from django.contrib import admin

from .models import CustomerAddress


@admin.register(CustomerAddress)
class CustomerAddressAdmin(admin.ModelAdmin):
    list_display = (
        "customer",
        "full_name",
        "city",
        "state",
        "postal_code",
        "is_default",
    )
    list_filter = ("is_default", "state", "country")
    search_fields = (
        "customer__user__email",
        "full_name",
        "phone",
        "postal_code",
    )

from django.urls import path

from .views import (
    address_create,
    address_delete,
    address_list,
    address_set_default,
    address_update,
)

app_name = "customers"

urlpatterns = [
    path("addresses/", address_list, name="address_list"),
    path("addresses/add/", address_create, name="address_create"),
    path("addresses/<int:address_id>/edit/", address_update, name="address_update"),
    path("addresses/<int:address_id>/delete/", address_delete, name="address_delete"),
    path(
        "addresses/<int:address_id>/default/",
        address_set_default,
        name="address_set_default",
    ),
]

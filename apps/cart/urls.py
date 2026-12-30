from django.urls import path

from .views import add_product, cart_page, remove_item, update_item

app_name = "cart"

urlpatterns = [
    path("", cart_page, name="cart_page"),
    path("add/<slug:slug>/", add_product, name="add_product"),
    path("update/<int:item_id>/", update_item, name="update_item"),
    path("remove/<int:item_id>/", remove_item, name="remove_item"),
]

from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from apps.catalog.models import Product

from .models import CartItem
from .services import (
    add_to_cart,
    get_cart_totals,
    get_or_create_cart,
    remove_cart_item,
    update_cart_item,
)


def cart_page(request):
    cart = get_or_create_cart(request)
    totals = get_cart_totals(cart)
    return render(
        request,
        "cart/cart.html",
        {
            "cart": cart,
            "items": cart.items.select_related("product", "product__category"),
            "totals": totals,
        },
    )


@require_POST
def add_product(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    cart = get_or_create_cart(request)
    try:
        quantity = int(request.POST.get("quantity", "1"))
        add_to_cart(cart, product, quantity)
        messages.success(request, f"{product.name} added to your bag.")
    except (ValidationError, ValueError) as error:
        messages.error(request, str(error))
    return redirect(request.POST.get("next", "cart:cart_page"))


@require_POST
def update_item(request, item_id):
    item = get_object_or_404(
        CartItem.objects.select_related("cart", "product"),
        pk=item_id,
    )
    cart = get_or_create_cart(request)
    if item.cart_id != cart.pk:
        messages.error(request, "This cart item does not belong to your cart.")
        return redirect("cart:cart_page")
    try:
        update_cart_item(item, int(request.POST.get("quantity", "1")))
    except (ValidationError, ValueError) as error:
        messages.error(request, str(error))
    return redirect("cart:cart_page")


@require_POST
def remove_item(request, item_id):
    item = get_object_or_404(
        CartItem.objects.select_related("cart"),
        pk=item_id,
    )
    cart = get_or_create_cart(request)
    if item.cart_id != cart.pk:
        messages.error(request, "This cart item does not belong to your cart.")
        return redirect("cart:cart_page")
    remove_cart_item(item)
    messages.success(request, "Product removed from your bag.")
    return redirect("cart:cart_page")

from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Category, Product


def product_list(request):
    products = Product.objects.filter(is_active=True).select_related("category")
    categories = Category.objects.filter(is_active=True)

    search_term = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()
    sort_mode = request.GET.get("sort", "featured")

    if search_term:
        products = products.filter(
            Q(name__icontains=search_term)
            | Q(brand__icontains=search_term)
            | Q(description__icontains=search_term)
            | Q(category__name__icontains=search_term)
        )

    if category_slug:
        products = products.filter(
            Q(category__slug=category_slug)
            | Q(category__parent__slug=category_slug)
        )

    if sort_mode == "price-low":
        products = products.order_by("price")
    elif sort_mode == "price-high":
        products = products.order_by("-price")
    elif sort_mode == "newest":
        products = products.order_by("-created_at")
    else:
        products = products.order_by("-created_at", "name")

    return render(
        request,
        "catalog/product_list.html",
        {
            "products": products,
            "categories": categories,
            "search_term": search_term,
            "category_slug": category_slug,
            "sort_mode": sort_mode,
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.filter(is_active=True)
        .select_related("category")
        .prefetch_related("images", "specifications"),
        slug=slug,
    )
    related_products = (
        Product.objects.filter(
            is_active=True,
            category=product.category,
        )
        .exclude(pk=product.pk)
        .select_related("category")[:4]
    )
    return render(
        request,
        "catalog/product_detail.html",
        {
            "product": product,
            "related_products": related_products,
        },
    )

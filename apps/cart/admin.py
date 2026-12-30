from django.contrib import admin

from .models import Cart, CartItem, FavoriteItem, FavoriteList


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("user", "session_key", "created_at", "updated_at")
    search_fields = ("user__email", "session_key")
    inlines = (CartItemInline,)


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("cart", "product", "quantity", "updated_at")
    search_fields = ("cart__user__email", "cart__session_key", "product__name")


class FavoriteItemInline(admin.TabularInline):
    model = FavoriteItem
    extra = 0


@admin.register(FavoriteList)
class FavoriteListAdmin(admin.ModelAdmin):
    list_display = ("user", "session_key", "created_at", "updated_at")
    search_fields = ("user__email", "session_key")
    inlines = (FavoriteItemInline,)


@admin.register(FavoriteItem)
class FavoriteItemAdmin(admin.ModelAdmin):
    list_display = ("favorite_list", "product", "created_at")
    search_fields = (
        "favorite_list__user__email",
        "favorite_list__session_key",
        "product__name",
    )

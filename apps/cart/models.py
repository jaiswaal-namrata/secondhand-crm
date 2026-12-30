from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from apps.catalog.models import Product


class Cart(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="cart",
    )
    session_key = models.CharField(
        max_length=40,
        null=True,
        blank=True,
        unique=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(
                    (models.Q(user__isnull=False) & models.Q(session_key__isnull=True))
                    | (models.Q(user__isnull=True) & models.Q(session_key__isnull=False))
                ),
                name="cart_has_user_or_session",
            )
        ]

    def __str__(self):
        if self.user:
            return f"Cart for {self.user.email}"
        return f"Guest cart {self.session_key}"

    def clean(self):
        if bool(self.user) == bool(self.session_key):
            raise ValidationError(
                "A cart must have either a user or a session key, but not both."
            )


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="cart_items",
    )
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("cart", "product"),
                name="unique_cart_product",
            )
        ]

    def __str__(self):
        return f"{self.cart} - {self.product.name} x {self.quantity}"

    def clean(self):
        if self.quantity < 1:
            raise ValidationError("Quantity must be at least one.")

    @property
    def line_total(self):
        return self.product.price * self.quantity


class FavoriteList(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="favorite_list",
    )
    session_key = models.CharField(
        max_length=40,
        null=True,
        blank=True,
        unique=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(
                    (models.Q(user__isnull=False) & models.Q(session_key__isnull=True))
                    | (models.Q(user__isnull=True) & models.Q(session_key__isnull=False))
                ),
                name="favorite_has_user_or_session",
            )
        ]

    def __str__(self):
        if self.user:
            return f"Favorites for {self.user.email}"
        return f"Guest favorites {self.session_key}"


class FavoriteItem(models.Model):
    favorite_list = models.ForeignKey(
        FavoriteList,
        on_delete=models.CASCADE,
        related_name="items",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="favorite_items",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("favorite_list", "product"),
                name="unique_favorite_product",
            )
        ]

    def __str__(self):
        return f"{self.favorite_list} - {self.product.name}"

from functools import wraps

from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .models import User


def has_role(user, *roles):
    return bool(
        user
        and user.is_authenticated
        and user.role in roles
    )


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(request, *args, **kwargs):
            if not has_role(request.user, *roles):
                raise PermissionDenied
            return view(request, *args, **kwargs)

        return wrapped

    return decorator


customer_required = role_required(User.Role.CUSTOMER)
staff_required = role_required(User.Role.STAFF, User.Role.ADMIN)
admin_required = role_required(User.Role.ADMIN)


class RoleRequiredMixin(UserPassesTestMixin):
    allowed_roles = ()

    def test_func(self):
        return has_role(self.request.user, *self.allowed_roles)

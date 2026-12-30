from django.urls import path

from .views import (
    CustomerLoginView,
    CustomerLogoutView,
    CustomerRegistrationView,
    StaffLoginView,
    role_redirect,
)

app_name = "accounts"

urlpatterns = [
    path("register/", CustomerRegistrationView.as_view(), name="register"),
    path("login/", CustomerLoginView.as_view(), name="login"),
    path("staff-login/", StaffLoginView.as_view(), name="staff_login"),
    path("logout/", CustomerLogoutView.as_view(), name="logout"),
    path("role-home/", role_redirect, name="role_redirect"),
]

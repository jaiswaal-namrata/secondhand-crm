from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import FormView

from .forms import (
    CustomerAuthenticationForm,
    CustomerRegistrationForm,
    StaffAuthenticationForm,
)
from .models import User


class CustomerRegistrationView(FormView):
    template_name = "accounts/register.html"
    form_class = CustomerRegistrationForm
    success_url = reverse_lazy("accounts:login")

    def form_valid(self, form):
        form.save()
        messages.success(
            self.request,
            "Customer account created. You can now sign in.",
        )
        return super().form_valid(form)


class CustomerLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = CustomerAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("accounts:role_redirect")

    def form_valid(self, form):
        guest_session_key = self.request.session.session_key
        response = super().form_valid(form)
        from apps.cart.services import merge_guest_cart, merge_guest_favorites

        merge_guest_cart(
            self.request,
            self.request.user,
            guest_session_key=guest_session_key,
        )
        merge_guest_favorites(
            self.request,
            self.request.user,
            guest_session_key=guest_session_key,
        )
        return response


class StaffLoginView(LoginView):
    template_name = "accounts/staff_login.html"
    authentication_form = StaffAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("accounts:role_redirect")


class CustomerLogoutView(LogoutView):
    next_page = reverse_lazy("accounts:login")


@login_required
def role_redirect(request):
    if request.user.role in (User.Role.STAFF, User.Role.ADMIN):
        return redirect("admin:index")
    return redirect("home")

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from apps.accounts.models import CustomerProfile
from apps.accounts.permissions import customer_required

from .forms import CustomerAddressForm
from .models import CustomerAddress


def get_customer_profile(request):
    profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
    return profile


@login_required
@customer_required
def address_list(request):
    customer = get_customer_profile(request)
    addresses = customer.addresses.all()
    return render(
        request,
        "customers/address_list.html",
        {"addresses": addresses},
    )


@login_required
@customer_required
def address_create(request):
    customer = get_customer_profile(request)
    if request.method == "POST":
        form = CustomerAddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.customer = customer
            address.save()
            messages.success(request, "Address saved.")
            return redirect("customers:address_list")
    else:
        form = CustomerAddressForm()
    return render(
        request,
        "customers/address_form.html",
        {"form": form, "action": "Add address"},
    )


@login_required
@customer_required
def address_update(request, address_id):
    customer = get_customer_profile(request)
    address = get_object_or_404(
        CustomerAddress,
        pk=address_id,
        customer=customer,
    )
    if request.method == "POST":
        form = CustomerAddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            messages.success(request, "Address updated.")
            return redirect("customers:address_list")
    else:
        form = CustomerAddressForm(instance=address)
    return render(
        request,
        "customers/address_form.html",
        {"form": form, "action": "Update address"},
    )


@login_required
@customer_required
@require_POST
def address_delete(request, address_id):
    customer = get_customer_profile(request)
    address = get_object_or_404(
        CustomerAddress,
        pk=address_id,
        customer=customer,
    )
    address.delete()
    messages.success(request, "Address removed.")
    return redirect("customers:address_list")


@login_required
@customer_required
@require_POST
def address_set_default(request, address_id):
    customer = get_customer_profile(request)
    address = get_object_or_404(
        CustomerAddress,
        pk=address_id,
        customer=customer,
    )
    address.is_default = True
    address.save()
    messages.success(request, "Default address updated.")
    return redirect("customers:address_list")

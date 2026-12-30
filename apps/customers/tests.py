from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import CustomerProfile, User
from .models import CustomerAddress


class CustomerAddressTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="address.customer@example.com",
            password="StrongPass!123",
            role=User.Role.CUSTOMER,
        )
        self.customer = CustomerProfile.objects.get(user=self.user)

    def test_customer_can_have_multiple_addresses(self):
        first = CustomerAddress.objects.create(
            customer=self.customer,
            full_name="Address Customer",
            phone="9876543210",
            address_line="10 Test Street",
            city="Mumbai",
            state="Maharashtra",
            postal_code="400001",
            is_default=True,
        )
        second = CustomerAddress.objects.create(
            customer=self.customer,
            full_name="Address Customer",
            phone="9876543210",
            address_line="20 Other Street",
            city="Pune",
            state="Maharashtra",
            postal_code="411001",
        )

        self.assertEqual(self.customer.addresses.count(), 2)
        self.assertTrue(first.is_default)
        self.assertFalse(second.is_default)

    def test_only_one_default_address(self):
        first = CustomerAddress.objects.create(
            customer=self.customer,
            full_name="Address Customer",
            phone="9876543210",
            address_line="10 Test Street",
            city="Mumbai",
            state="Maharashtra",
            postal_code="400001",
            is_default=True,
        )
        second = CustomerAddress.objects.create(
            customer=self.customer,
            full_name="Address Customer",
            phone="9876543210",
            address_line="20 Other Street",
            city="Pune",
            state="Maharashtra",
            postal_code="411001",
            is_default=True,
        )

        first.refresh_from_db()
        self.assertFalse(first.is_default)
        self.assertTrue(second.is_default)


class CustomerAddressViewTests(TestCase):
    def setUp(self):
        self.password = "StrongPass!123"
        self.user = User.objects.create_user(
            email="address.views@example.com",
            password=self.password,
            role=User.Role.CUSTOMER,
        )
        self.customer = CustomerProfile.objects.get(user=self.user)
        self.client.force_login(self.user)

    def test_address_create_and_default(self):
        response = self.client.post(
            reverse("customers:address_create"),
            {
                "full_name": "Address Customer",
                "phone": "9876543210",
                "address_line": "10 Test Street",
                "city": "Mumbai",
                "state": "Maharashtra",
                "postal_code": "400001",
                "country": "India",
                "is_default": "on",
            },
        )

        self.assertRedirects(
            response,
            reverse("customers:address_list"),
            fetch_redirect_response=False,
        )
        address = CustomerAddress.objects.get(customer=self.customer)
        self.assertTrue(address.is_default)

    def test_customer_cannot_edit_another_customer_address(self):
        other_user = User.objects.create_user(
            email="other.address@example.com",
            password=self.password,
            role=User.Role.CUSTOMER,
        )
        other_customer = CustomerProfile.objects.get(user=other_user)
        other_address = CustomerAddress.objects.create(
            customer=other_customer,
            full_name="Other Customer",
            phone="9876543210",
            address_line="20 Other Street",
            city="Pune",
            state="Maharashtra",
            postal_code="411001",
        )

        response = self.client.get(
            reverse("customers:address_update", args=[other_address.pk])
        )
        self.assertEqual(response.status_code, 404)

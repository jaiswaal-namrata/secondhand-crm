from django.contrib.messages import get_messages
from django.test import TestCase
from django.urls import reverse

from .forms import AdminUserCreationForm
from .models import CustomerProfile, StaffProfile, User
from .permissions import has_role


class UserRoleTests(TestCase):
    def test_customer_role_creates_customer_profile(self):
        user = User.objects.create_user(
            email="customer@example.com",
            password="StrongPass!123",
            role=User.Role.CUSTOMER,
        )

        self.assertTrue(user.is_customer)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertTrue(CustomerProfile.objects.filter(user=user).exists())

    def test_staff_role_creates_staff_profile(self):
        user = User.objects.create_user(
            email="staff@example.com",
            password="StrongPass!123",
            role=User.Role.STAFF,
        )

        self.assertTrue(user.is_staff_member)
        self.assertTrue(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertTrue(StaffProfile.objects.filter(user=user).exists())

    def test_admin_role_has_full_django_access(self):
        user = User.objects.create_superuser(
            email="admin@example.com",
            password="StrongPass!123",
        )

        self.assertTrue(user.is_admin)
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertTrue(StaffProfile.objects.filter(user=user).exists())

    def test_role_permissions_helper(self):
        customer = User.objects.create_user(
            email="role-helper@example.com",
            password="StrongPass!123",
        )

        self.assertTrue(has_role(customer, User.Role.CUSTOMER))
        self.assertFalse(has_role(customer, User.Role.STAFF, User.Role.ADMIN))

    def test_admin_user_creation_form_sets_username_and_staff_profile(self):
        form = AdminUserCreationForm(
            data={
                "email": "new.staff@example.com",
                "role": User.Role.STAFF,
                "password1": "StaffStrong!123",
                "password2": "StaffStrong!123",
            }
        )

        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()
        self.assertEqual(user.username, user.email)
        self.assertTrue(user.is_staff)
        self.assertTrue(StaffProfile.objects.filter(user=user).exists())


class AccountViewTests(TestCase):
    def setUp(self):
        self.customer_password = "StrongPass!123"
        self.customer = User.objects.create_user(
            email="customer@example.com",
            password=self.customer_password,
            role=User.Role.CUSTOMER,
        )
        self.staff_password = "StaffPass!123"
        self.staff = User.objects.create_user(
            email="staff@example.com",
            password=self.staff_password,
            role=User.Role.STAFF,
        )

    def test_registration_creates_customer_and_profile(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "full_name": "New Customer",
                "email": "new.customer@example.com",
                "password1": "NewStrong!123",
                "password2": "NewStrong!123",
            },
        )

        self.assertRedirects(
            response,
            reverse("accounts:login"),
            fetch_redirect_response=False,
        )
        user = User.objects.get(email="new.customer@example.com")
        self.assertEqual(user.role, User.Role.CUSTOMER)
        self.assertEqual(user.first_name, "New")
        self.assertEqual(user.last_name, "Customer")
        self.assertTrue(CustomerProfile.objects.filter(user=user).exists())
        messages = list(get_messages(response.wsgi_request))
        self.assertTrue(any("Customer account created" in str(item) for item in messages))

    def test_customer_login_redirects_to_role_home(self):
        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "customer@example.com",
                "password": self.customer_password,
            },
        )

        self.assertRedirects(
            response,
            reverse("accounts:role_redirect"),
            fetch_redirect_response=False,
        )
        role_home = self.client.get(reverse("accounts:role_redirect"))
        self.assertRedirects(
            role_home,
            reverse("home"),
            fetch_redirect_response=False,
        )

    def test_staff_login_redirects_to_django_admin(self):
        response = self.client.post(
            reverse("accounts:staff_login"),
            {
                "username": "staff@example.com",
                "password": self.staff_password,
            },
        )

        self.assertRedirects(
            response,
            reverse("accounts:role_redirect"),
            fetch_redirect_response=False,
        )
        role_home = self.client.get(reverse("accounts:role_redirect"))
        self.assertRedirects(
            role_home,
            reverse("admin:index"),
            fetch_redirect_response=False,
        )

    def test_customer_cannot_use_staff_login(self):
        response = self.client.post(
            reverse("accounts:staff_login"),
            {
                "username": "customer@example.com",
                "password": self.customer_password,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)
        self.assertTrue(response.context["form"].errors)

    def test_staff_cannot_use_customer_login(self):
        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "staff@example.com",
                "password": self.staff_password,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)
        self.assertTrue(response.context["form"].errors)

    def test_inactive_staff_cannot_use_staff_login(self):
        self.staff.staff_profile.is_active_staff = False
        self.staff.staff_profile.save()
        response = self.client.post(
            reverse("accounts:staff_login"),
            {
                "username": "staff@example.com",
                "password": self.staff_password,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)
        self.assertTrue(response.context["form"].errors)

    def test_logout_redirects_to_customer_login(self):
        self.client.force_login(self.customer)
        response = self.client.post(reverse("accounts:logout"))

        self.assertRedirects(
            response,
            reverse("accounts:login"),
            fetch_redirect_response=False,
        )

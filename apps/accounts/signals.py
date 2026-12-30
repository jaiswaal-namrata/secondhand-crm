from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import CustomerProfile, StaffProfile, User


@receiver(post_save, sender=User)
def create_role_profile(sender, instance, **kwargs):
    if instance.role == User.Role.CUSTOMER:
        CustomerProfile.objects.get_or_create(user=instance)
    elif instance.role in (User.Role.STAFF, User.Role.ADMIN):
        StaffProfile.objects.get_or_create(user=instance)

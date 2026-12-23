
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        SUPER_ADMIN = 'super_admin', 'Super Admin'
        ADMIN = 'admin', 'Administrator'
        PHARMACIST = 'pharmacist', 'Pharmacist'
        CASHIER = 'cashier', 'Cashier'
        INVENTORY_MANAGER = 'inventory_manager', 'Inventory Manager'
        ACCOUNTANT = 'accountant', 'Accountant'
        UNASSIGNED = 'unassigned', 'Unassigned'

    role = models.CharField(
        max_length=30,
        choices=Role.choices,
        default=Role.UNASSIGNED,
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True,
    )

    def __str__(self):
        return self.get_full_name() or self.username

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model that extends Django's AbstractUser.
    Additional fields can be added here if needed in the future.
    """
    # example extra field:
    # phone = models.CharField(max_length=20, blank=True)
    pass

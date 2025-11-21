from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    is_email_verified = models.BooleanField(default=False)
    confirmation_code = models.CharField(max_length=6, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def save(self, *args, **kwargs):
        if not self.pk and not self.is_superuser:
            self.is_active = False
        if self.is_superuser:
            self.is_active = True
            self.is_email_verified = True
        super().save(*args, **kwargs)


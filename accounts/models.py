from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model
from django.urls import reverse

class CustomUser(AbstractUser):
    date_of_birth = models.DateField(null=True, blank=True)


class Profile(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        null=True,
        on_delete=models.CASCADE,
    )

    def __str__ (self):
        return str(self.user)
    
    def get_absolute_url(self):
        return reverse('profile', args=[str(self.id)])
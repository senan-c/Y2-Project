from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model
from django.urls import reverse
from shop.models import CableProduct, RouterProduct

class CustomUser(AbstractUser):
    date_of_birth = models.DateField(null=True, blank=True)


class Profile(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        null=True,
        on_delete=models.CASCADE,
    )

    cable_wishlist = models.ManyToManyField(CableProduct, blank=True, null=True)
    router_wishlist = models.ManyToManyField(RouterProduct, blank=True, null=True)

    def __str__ (self):
        return str(self.user)
    
    def get_absolute_url(self):
        return reverse('profile', args=[str(self.id)])
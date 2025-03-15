from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model
from django.urls import reverse
from shop.models import Booking, CableProduct

class CustomUser(AbstractUser):
    date_of_birth = models.DateField(null=True, blank=True)


class Profile(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        null=True,
        on_delete=models.CASCADE,
    )

    current_booking = models.ForeignKey(Booking, on_delete=models.SET_NULL, null=True, related_name='profiles', blank=True)
    cable_wishlist = models.ManyToManyField(CableProduct, null=True, blank=True)

    def __str__ (self):
        return str(self.user)
    
    def get_absolute_url(self):
        return reverse('profile', args=[str(self.id)])
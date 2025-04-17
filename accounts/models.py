from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model
from django.urls import reverse
from shop.models import CableProduct, RouterProduct
from django.db.models.signals import post_save
from django.dispatch import receiver

class CustomUser(AbstractUser):
    date_of_birth = models.DateField(null=True, blank=True)


class Profile(models.Model):
    img = models.ImageField(upload_to = 'profiles', default='profiles/default_avatar.png', null=True, blank=True)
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
    
@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        print(f"Creating profile for user: {instance}")  # Debugging
        Profile.objects.create(user=instance)

@receiver(post_save, sender=CustomUser)
def save_user_profile(sender, instance, **kwargs):
    print(f"Saving profile for user: {instance}")  # Debugging
    instance.profile.save()
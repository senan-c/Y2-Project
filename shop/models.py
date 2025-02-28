from django.db import models
import uuid

class CableProduct(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    category = models.CharField(max_length=10)
    max_speed = models.IntegerField()
    max_bandwidth = models.IntegerField()
    shielding = models.CharField(max_length=50)
    official_standard = models.BooleanField()
    img = models.ImageField(upload_to = 'media/cables', blank=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'cable'
        verbose_name_plural = 'cables'

    def __str__(self):
        return self.name

class Booking(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    
    profile = models.ForeignKey(
        "accounts.Profile",
        on_delete=models.CASCADE,
        related_name="bookings",
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)
    booking_date = models.DateTimeField()
    location = models.CharField(max_length=100)
    eircode = models.CharField(max_length=10)
    phone_number = models.CharField(max_length=15)

    class Meta:
        ordering = ('booking_date',)
        verbose_name = 'booking'
        verbose_name_plural = 'bookings'

    def __str__(self):
        return self.name
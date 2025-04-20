from django.db import models
from django.urls import reverse
import uuid
from django.conf import settings
from django.core.exceptions import ValidationError


class Category(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank= True)
    img = models.ImageField(upload_to = 'category', blank=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

class CableProduct(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    max_speed = models.IntegerField()
    max_bandwidth = models.IntegerField()
    shielding = models.CharField(max_length=50)
    official_standard = models.BooleanField()
    img = models.ImageField(upload_to = 'cables', blank=True)
    stock = models.IntegerField(default=0)

    class Meta:
        ordering = ('name',)
        verbose_name = 'cable'
        verbose_name_plural = 'cables'
        
    def get_model_name(self):
        return self.__class__.__name__.lower()
    
    def __str__(self):
        return str(self.name)
    
    def get_absolute_url(self):
        return reverse('shop:cable_detail', args=[self.id])

class Booking(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=100)
    booking_date = models.DateField(null=True, blank=True)
    booking_time = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=100)
    eircode = models.CharField(max_length=10)
    phone_number = models.CharField(max_length=15)
    price = models.DecimalField(default=100.00, max_digits=6, decimal_places=2)
    status = models.CharField(max_length=10, default='Unpaid')


    class Meta:
        ordering = ('booking_date',)
        verbose_name = 'booking'
        verbose_name_plural = 'bookings'

    def __str__(self):
        return self.name
    
    def clean(self):
        if self.booking_date and self.booking_time:
            conflicting_bookings = Booking.objects.filter(
                booking_date=self.booking_date,
                booking_time=self.booking_time,
            ).exclude(id=self.id)
            if conflicting_bookings.exists():
                raise ValidationError("This booking conflicts with an existing booking at the same time.")
            
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
    
class RouterProduct(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
       
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    connectivity_type = models.CharField(max_length=50)
    num_of_ports = models.IntegerField()
    transfer_rate = models.CharField(max_length=255)
    frequency_band = models.CharField(max_length=255)
    lan_port_bandwidth = models.IntegerField()
    max_upstream_rate = models.CharField(max_length=255)
    security_protocol = models.CharField(max_length=255)
    frequency = models.IntegerField()
    operate_system = models.CharField(max_length=255)
    antenna_type = models.CharField(max_length=255)
    cable_recommendation = models.ForeignKey(CableProduct, on_delete=models.CASCADE, null=True)
    img = models.ImageField(upload_to = 'routers', blank=True)
    stock = models.IntegerField(default=0)

    class Meta:
        ordering = ('name',)
        verbose_name = 'router'
        verbose_name_plural = 'routers'
        
    def get_model_name(self):
        return self.__class__.__name__.lower()
    
    def __str__(self):
        return str(self.name)
    
    def get_absolute_url(self):
        return reverse('shop:router_detail', args=[self.id])
    

class CableReview(models.Model):
    cable = models.ForeignKey(CableProduct, on_delete=models.CASCADE)
    review = models.CharField(max_length=200)
    rating = models.IntegerField(default=1, choices=[(i, i) for i in range(1, 6)])
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        reviews = CableReview.objects.filter(cable=self.cable)
        total_rating = sum(review.rating for review in reviews)
        self.cable.rating = total_rating / reviews.count()
        self.cable.save()

    def __str__(self):
        return f"{self.user} - {self.rating}/5"
    

class RouterReview(models.Model):
    router = models.ForeignKey(RouterProduct, on_delete=models.CASCADE)
    review = models.CharField(max_length=200)
    rating = models.IntegerField(default=1, choices=[(i, i) for i in range(1, 6)])
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Update the average rating of the associated router
        reviews = RouterReview.objects.filter(router=self.router)
        total_rating = sum(review.rating for review in reviews)
        self.router.rating = total_rating / reviews.count()
        self.router.save()

    def __str__(self):
        return f"{self.user} - {self.rating}/5"
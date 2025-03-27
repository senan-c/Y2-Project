from django.db import models
from shop.models import CableProduct, RouterProduct, Booking

class Cart(models.Model):
    cart_id = models.CharField(max_length=250, blank=True)
    date_added = models.DateField(auto_now_add=True)
    
    class Meta:
        db_table = 'Cart'
        ordering = ['date_added']

    def __str__(self):
        return self.cart_id

class CableCartItem(models.Model):
    product = models.ForeignKey(CableProduct, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    active = models.BooleanField(default=True)
    type = "Cable"
    
    class Meta:
        db_table = 'CableCartItem'

    def sub_total(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return str(self.product)

class RouterCartItem(models.Model):
    product = models.ForeignKey(RouterProduct, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    active = models.BooleanField(default=True)
    type = "Router"
    
    class Meta:
        db_table = 'RouterCartItem'

    def sub_total(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return str(self.product)
    

class BookingCartItem(models.Model):
    product = models.ForeignKey(Booking, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    active = models.BooleanField(default=True)
    type = "Booking"
    
    class Meta:
        db_table = 'BookingCartItem'

    def sub_total(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return str(self.product)
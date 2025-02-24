from django.db import models

class CableProducts(models.Model):
    category = models.CharField(max_length=10)
    max_speed = models.IntegerField()
    max_bandwidth = models.IntegerField()
    shielding = models.CharField(max_length=50)
    official_standard = models.BooleanField()
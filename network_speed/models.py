from django.db import models
from django.conf import settings

class SpeedTestResult(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    download_speed = models.FloatField()  
    upload_speed = models.FloatField()    
    ping = models.FloatField()              
    server_name = models.CharField(max_length=255)
    server_country = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Speed Test Result for {self.user.username} on {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
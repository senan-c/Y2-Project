from django.urls import path
from .views import HomePageView, new_booking

app_name = 'shop'

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('new_booking/', new_booking, name='new_booking'),
]

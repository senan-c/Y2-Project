from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'),
    path('new_booking/', views.new_booking, name='new_booking'),
    path('new_booking/booking_success/', views.BookingSuccessView.as_view(), name='booking_success'),
    path('<uuid:cable_id>/', views.cable_detail, name = 'cable_detail'),
    path('all_products/', views.AllProducts.as_view(), name='all_products'),
]

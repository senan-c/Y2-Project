from django.urls import path
from . import views

app_name='cart'

urlpatterns = [
    path('add_cable/<uuid:product_id>/', views.add_cart_cable, name='add_cart_cable'),
    path('add_router/<uuid:product_id>/', views.add_cart_router, name='add_cart_router'),
    path('add_booking/<uuid:product_id>/', views.add_cart_booking, name='add_cart_booking'),
    path('', views.cart_detail, name='cart_detail'),
    path('remove/cable/<uuid:product_id>/', views.cable_cart_remove, name='cable_cart_remove'),
    path('remove/router/<uuid:product_id>/', views.router_cart_remove, name='router_cart_remove'),
    path('full_remove/cable/<uuid:product_id>/', views.cable_full_remove, name='cable_full_remove'),
    path('full_remove/router/<uuid:product_id>/', views.router_full_remove, name='router_full_remove'),
    path('full_remove/booking/<uuid:product_id>/', views.booking_full_remove, name='booking_full_remove'),
    path('new_order/', views.create_order, name='new_order'),
]

from django.urls import path
from . import views

app_name='orders'

urlpatterns = [
    path('/new_order/<int:pk>/', views.order_detail, name='order_detail'),
]
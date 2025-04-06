from django.urls import path
from . import views

app_name='order'

urlpatterns = [
    path('/new_order/<int:pk>/', views.order_detail, name='order_complete'),
    path('history/', views.orderHistory.as_view(), name='order_history'),
    path('<int:order_id>/', views.orderDetail.as_view(), name='order_detail'),
]
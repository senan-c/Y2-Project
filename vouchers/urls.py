from django.urls import path
from . import views 

app_name = 'vouchers'

urlpatterns = [
    path('apply/', views.voucher_apply, name='apply'),
    path('remove/', views.voucher_remove, name='remove')
]

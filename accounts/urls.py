from django.urls import path
from .views import ProfileView

urlpatterns = [
    path('profile/<uuid:pk>/', ProfileView.as_view(), name='profile'),
]
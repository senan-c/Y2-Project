from django.urls import path
from .views import ProfileView, SignUpView

app_name = 'accounts'

urlpatterns = [
    path('profile/<uuid:pk>/', ProfileView.as_view(), name='profile'),
    path('signup/', SignUpView.as_view(), name='signup'),
]
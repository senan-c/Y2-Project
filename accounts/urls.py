from django.urls import path
from .views import profile_detail, SignUpView

app_name = 'accounts'

urlpatterns = [
    path('profile/<uuid:profile_id>/', profile_detail, name = 'profile_detail'),
    path('signup/', SignUpView.as_view(), name='signup'),
]
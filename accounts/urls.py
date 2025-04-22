from django.urls import path 
from .views import SignUpView, ChangePasswordView
from . import views
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy


app_name = 'accounts'

urlpatterns = [
    path('profile/<int:pk>/', views.profile_detail, name = 'profile_detail'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('edit_password/', ChangePasswordView.as_view(), name='edit_password'),
    path('edit_password_success/', auth_views.PasswordChangeDoneView.as_view(template_name='edit_password_success.html'), name='edit_password_success'),
    path('wishlist_cable/<uuid:product_id>/', views.add_wishlist_cable, name='add_wishlist_cable'),
    path('remove_wishlist_cable/<uuid:product_id>/', views.remove_wishlist_cable, name='remove_wishlist_cable'),
    path('wishlist_router/<uuid:product_id>/', views.add_wishlist_router, name='add_wishlist_router'),
    path('remove_wishlist_router/<uuid:product_id>/', views.remove_wishlist_router, name='remove_wishlist_router'),
    path('edit_profile/<int:pk>/', views.edit_profile, name="edit_profile"),
]
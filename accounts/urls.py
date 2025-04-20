from django.urls import path 
from .views import SignUpView
from . import views
from django.contrib.auth import views as auth_views


app_name = 'accounts'

urlpatterns = [
    path('profile/<int:pk>/', views.profile_detail, name = 'profile_detail'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('password_change/', auth_views.PasswordChangeView.as_view(template_name='password_change.html'), name='password_change'),
    path('password_change_done/', auth_views.PasswordChangeDoneView.as_view(template_name='password_change_done.html'), name='password_change_done'),
    path('wishlist_cable/<uuid:product_id>/', views.add_wishlist_cable, name='add_wishlist_cable'),
    path('remove_wishlist_cable/<uuid:product_id>/', views.remove_wishlist_cable, name='remove_wishlist_cable'),
    path('wishlist_router/<uuid:product_id>/', views.add_wishlist_router, name='add_wishlist_router'),
    path('remove_wishlist_router/<uuid:product_id>/', views.remove_wishlist_router, name='remove_wishlist_router'),
    path('edit_profile/<int:pk>/', views.edit_profile, name="edit_profile"),
]
from django.urls import path 
from .views import SignUpView, ChangePasswordView, EditPasswordSuccessView
from . import views
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy


app_name = 'accounts'

urlpatterns = [
    path('profile/<int:pk>/', views.profile_detail, name = 'profile_detail'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('edit_password/', ChangePasswordView.as_view(), name='edit_password'), # https://medium.com/@iamalisaleh/how-to-create-a-change-password-view-in-django-176fe4a08839 for the password change
    path('edit_password_success/', EditPasswordSuccessView.as_view(), name='edit_password_success'),
    path('wishlist_cable/<uuid:product_id>/', views.add_wishlist_cable, name='add_wishlist_cable'),
    path('remove_wishlist_cable/<uuid:product_id>/', views.remove_wishlist_cable, name='remove_wishlist_cable'),
    path('wishlist_router/<uuid:product_id>/', views.add_wishlist_router, name='add_wishlist_router'),
    path('remove_wishlist_router/<uuid:product_id>/', views.remove_wishlist_router, name='remove_wishlist_router'),
    path('edit_profile/<int:pk>/', views.edit_profile, name="edit_profile"),
]
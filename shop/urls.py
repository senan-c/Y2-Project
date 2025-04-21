from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views
from .views import SearchResultsListView, AboutUsPageView, NewBookingView, AddCableReviewView, AddRouterReviewView

app_name = 'shop'

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'),
    path('new_booking/', NewBookingView.as_view(), name='new_booking'),
    path('new_booking/<uuid:booking_id>/', views.new_booking, name='booking_success'),
    path('cables/<uuid:cable_id>/', views.cable_detail, name = 'cable_detail'),
    path('routers/<uuid:router_id>/', views.router_detail, name = 'router_detail'),
    path('all_products/', views.AllProducts.as_view(), name='all_products'),
    path('all_products/filter/cables',views.FilterCableListView.as_view(), name="cable_filter"),
    path('all_products/filter_price/cables',views.filter_cable_price, name="cable_filter_price"),
    path('all_products/filter_price/routers',views.filter_router_price, name="router_filter_price"),
    path('all_products/filter/routers',views.FilterRouterListView.as_view(), name="router_filter"),
    path('edit/cable/<uuid:cable_id>/', views.edit_cable, name="edit_cable"),
    path('edit/router/<uuid:router_id>/', views.edit_router, name="edit_router"),
    path('cable_review/<uuid:cable_id>/', AddCableReviewView.as_view(), name='add_cable_review'),
    path('router_review/<uuid:router_id>/', AddRouterReviewView.as_view(), name='add_router_review'),
    path('cable_review/<int:pk>/delete', views.CableReviewDeleteView.as_view(), name='delete_cable_review'),
    path('router_review/<int:pk>/delete', views.RouterReviewDeleteView.as_view(), name='delete_router_review'),
    path('search/', SearchResultsListView.as_view(), name='search_results'),
    path('about_us/', AboutUsPageView.as_view(), name="about_us"),
    path('bookings/', views.bookingCheck.as_view(), name='bookings'),
    path('stock_control/', views.AllStock.as_view(), name='stock_control'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

from django.views.generic import ListView
from .models import CableProduct
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.views.generic import TemplateView

class HomePageView(TemplateView):
    template_name = 'home.html'

class AllCableProducts(ListView):
    model = CableProduct
    template_name = "all_products.html"
    context_object_name = "all_products"
    

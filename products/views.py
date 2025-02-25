from django.views.generic import ListView
from .models import CableProducts
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, InvalidPage

class AllCableProducts(ListView):
    model = CableProducts
    template_name = "all_products.html"
    context_object_name = "all_products"
    

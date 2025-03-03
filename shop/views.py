from django.views.generic import ListView
from .models import CableProduct, RouterProduct
from .forms import BookingForm
from itertools import chain
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.views.generic import TemplateView
from django.shortcuts import redirect

class HomePageView(TemplateView):
    template_name = 'home.html'

class BookingSuccessView(TemplateView):
    template_name = 'booking_success.html'

class AllProducts(ListView):
    template_name = "all_products.html"
    context_object_name = "all_products"
    
    def get_queryset(self):
        cable_products = CableProduct.objects.all()
        router_products = RouterProduct.objects.all()
        
        all_products = list(chain(cable_products, router_products))
        
        return all_products

def cable_detail(request, cable_id):
    cable = get_object_or_404(CableProduct, id=cable_id)
    return render(request, 'products/cable_product.html', {'cable':cable})

def router_detail(request, router_id):
    router = get_object_or_404(RouterProduct, id=router_id)
    return render(request, 'products/router_product.html', {'router':router})
    
def new_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('shop:booking_success')
    else:
        form = BookingForm()

    return render(request, 'products/booking.html', {'form':form})
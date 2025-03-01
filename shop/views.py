from django.views.generic import ListView
from .models import CableProduct
from .forms import BookingForm
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.views.generic import TemplateView
from django.shortcuts import redirect

class HomePageView(TemplateView):
    template_name = 'home.html'

class BookingSuccessView(TemplateView):
    template_name = 'booking_success.html'

class AllCableProducts(ListView):
    model = CableProduct
    template_name = "all_products.html"
    context_object_name = "all_products"

def cable_detail(request, category_id, cable_id):
    cable = get_object_or_404(CableProduct, category_id=category_id, id=cable_id)
    return render(request, 'shop/cable_product.html', {'cable':cable})
    
def new_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('shop:booking_success')
    else:
        form = BookingForm()

    return render(request, 'products/booking.html', {'form':form})
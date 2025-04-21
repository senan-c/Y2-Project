from django.views.generic import ListView, DeleteView
from .models import CableProduct, RouterProduct, Category, CableReview, RouterReview, Booking
from .forms import BookingForm, CableProductForm, RouterProductForm, CableReviewForm, RouterReviewForm
from itertools import chain
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.views.generic import TemplateView
from django.shortcuts import redirect
from django.db.models import Q
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from cart.models import Cart, BookingCartItem
from .mixins import RefererCheckMixin

class HomePageView(ListView):
    model = CableProduct
    template_name = 'home.html'
    context_object_name = 'cables'

    paginate_by = 3
    queryset = CableProduct.objects.all()
    
class AboutUsPageView(TemplateView):
    template_name = 'about_us.html'
    context_object_name = 'about'

class CategoryListView(ListView):
    model = Category
    template_name = 'all_products.html'
    context_object_name = 'all_categories'

class AllProducts(TemplateView):
    template_name = "all_products.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['cables'] = CableProduct.objects.all()
        context['routers'] = RouterProduct.objects.all()
        return context
    
class FilterCableListView(ListView):
    model = CableProduct
    context_object_name = 'cables'
    template_name = 'products_filtered.html'

    def get_queryset(self):
        query = self.request.GET.get('q')
        return CableProduct.objects.filter(Q(category = query))

    def get_context_data(self, **kwargs):
        context = super(FilterCableListView, self).get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q')

        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context
    
def filter_cable_price(request):
    qs = CableProduct.objects.all()
    categories = Category.objects.all()

    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")

    if max_price != '' and max_price is not None:
        qs = qs.filter(price__gte=min_price)

    if min_price != '' and min_price is not None:
        qs = qs.filter(price__lte=max_price)

    context = {
        'cables':qs,
        'categories': categories
    }

    return render(request, 'products_filtered.html', context)


def filter_router_price(request):
    qs = RouterProduct.objects.all()
    categories = Category.objects.all()

    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")

    if max_price != '' and max_price is not None:
        qs = qs.filter(price__gte=min_price)

    if min_price != '' and min_price is not None:
        qs = qs.filter(price__lte=max_price)

    context = {
        'routers':qs,
        'categories': categories
    }

    return render(request, 'products_filtered.html', context)
    
class FilterRouterListView(ListView):
    model = RouterProduct

    context_object_name = 'routers'
    template_name = 'products_filtered.html'

    def get_queryset(self):
        query = self.request.GET.get('q')
        return RouterProduct.objects.filter(Q(connectivity_type = query))

    def get_context_data(self, **kwargs):
        context = super(FilterRouterListView, self).get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q')

        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context

def cable_detail(request, cable_id):
    cable = get_object_or_404(CableProduct, id=cable_id)
    users = []
    total = 0
    count = 0

    for i in CableReview.objects.all():
        if i.cable == cable:
            users.append(i.user)
            total += i.rating
            count += 1

    if total != 0:
        avg_review = int(total / count)

    else:
        avg_review = 0

    return render(request, 'products/cable_product.html', {'cable':cable, 'users':users, 'avg_review':avg_review})

def router_detail(request, router_id):
    router = get_object_or_404(RouterProduct, id=router_id)
    cable = CableProduct.objects.filter(name = router.cable_recommendation)

    users = []
    total = 0
    count = 0

    for i in RouterReview.objects.all():
        if i.router == router:
            users.append(i.user)
            total += i.rating
            count += 1

    if total != 0:
        avg_review = int(total / count)

    else:
        avg_review = 0
    return render(request, 'products/router_product.html', {'router':router, 'cable':cable, 'users':users, 'avg_review':avg_review})
    
def new_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.profile = request.user.profile
            booking.save()
            print(f"Booking time saved: {booking.booking_time}")
            
            return render(request, 'booking_success.html', {'booking': booking})
    else:
        form = BookingForm()

    return render(request, 'products/booking.html', {'form': form})

class NewBookingView(RefererCheckMixin, View):
    def get(self, request):
        form = BookingForm()
        return render(request, 'products/booking.html', {'form': form})

    def post(self, request):
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.profile = request.user.profile
            booking.save()
            return render(request, 'booking_success.html', {'booking': booking})
        return render(request, 'products/booking.html', {'form': form})

def edit_cable(request, cable_id):
    cable = CableProduct.objects.get(id=cable_id)

    if request.method == 'POST':
        form = CableProductForm(request.POST, request.FILES, instance=cable)
        if form.is_valid():
            form.save()
            return redirect('shop:stock_control')
        
    else:
        form = CableProductForm(instance=cable)

    return render(request, 'products/edit_cable.html', {'form':form})

def edit_router(request, router_id):
    router = RouterProduct.objects.get(id=router_id)

    if request.method == 'POST':
        form = RouterProductForm(request.POST, request.FILES, instance=router)
        if form.is_valid():
            form.save()
            return redirect('shop:stock_control')
        
    else:
        form = RouterProductForm(instance=router)

    return render(request, 'products/edit_router.html', {'form':form})

def add_cable_review(request, cable_id):
    cable = get_object_or_404(CableProduct, id=cable_id)

    if request.method == 'POST':
        form = CableReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.cable = cable
            review.user = request.user
            review.save()
            return redirect('shop:cable_detail', cable_id=cable.id)
    else:
        form = CableReviewForm()

    total = 0
    count = 0

    for i in CableReview.objects.all():
        if i.cable == cable:
            total += i.rating
            count += 1

    if total != 0:
        avg_review = int(total / count)

    else:
        avg_review = 0

    context = {
        'cable': cable,
        'form': form,
        'avg_review':avg_review
    }
    return render(request, "products/add_cable_review.html", context)


def add_router_review(request, router_id):
    router = get_object_or_404(RouterProduct, id=router_id)

    if request.method == 'POST':
        form = RouterReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.router = router
            review.user = request.user
            review.save()
            return redirect('shop:router_detail', router_id=router.id)
    else:
        form = RouterReviewForm()

    total = 0
    count = 0

    for i in RouterReview.objects.all():
        if i.router == router:
            total += i.rating
            count += 1

    if total != 0:
        avg_review = int(total / count)

    else:
        avg_review = 0

    context = {
        'router': router,
        'form': form,
        'avg_review': avg_review
    }
    return render(request, "products/add_router_review.html", context)


class AddCableReviewView(RefererCheckMixin, View):
    def get(self, request, cable_id):
        cable = get_object_or_404(CableProduct, id=cable_id)
        form = CableReviewForm()
        return render(request, "products/add_cable_review.html", {'cable': cable, 'form': form})

    def post(self, request, cable_id):
        cable = get_object_or_404(CableProduct, id=cable_id)
        form = CableReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.cable = cable
            review.user = request.user
            review.save()
            return redirect('shop:cable_detail', cable_id=cable.id)
        return render(request, "products/add_cable_review.html", {'cable': cable, 'form': form})


class AddRouterReviewView(RefererCheckMixin, View):
    def get(self, request, router_id):
        router = get_object_or_404(RouterProduct, id=router_id)
        form = RouterReviewForm()
        return render(request, "products/add_router_review.html", {'router': router, 'form': form})

    def post(self, request, router_id):
        router = get_object_or_404(RouterProduct, id=router_id)
        form = RouterReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.router = router
            review.user = request.user
            review.save()
            return redirect('shop:router_detail', router_id=router.id)
        return render(request, "products/add_router_review.html", {'router': router, 'form': form})


class CableReviewDeleteView(DeleteView):
    model = CableReview
    template_name = 'delete_cable_review.html'
    success_url = reverse_lazy('shop:all_products')


class RouterReviewDeleteView(DeleteView):
    model = RouterReview
    template_name = 'delete_router_review.html'
    success_url = reverse_lazy('shop:all_products')


class SearchResultsListView(ListView):
    template_name = 'search_results.html'
    context_object_name = 'results'
    paginate_by = 10
    
    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            cable_results = CableProduct.objects.filter(
                Q(name__icontains=query) | 
                Q(official_standard__icontains=query) | 
                Q(shielding__icontains=query)
            )
            router_results = RouterProduct.objects.filter(
                Q(name__icontains=query) | 
                Q(connectivity_type__icontains=query) | 
                Q(security_protocol__icontains=query)
            )
            return list(chain(cable_results, router_results))
        return []
    

class bookingCheck(LoginRequiredMixin, View):
    def get (self, request):
        if request.user.is_authenticated:
            f_name = str(request.user.first_name)
            s_name = str(request.user.last_name)

            cart = request.session.session_key
            if not cart:
                cart = request.session.create()
                booking_cart_items = None

            else:
                try:
                    cart = Cart.objects.get(cart_id=cart)
                    booking_cart_items = BookingCartItem.objects.filter(active=True, cart=cart.id)

                except Cart.DoesNotExist:
                    booking_cart_items = None
            
            booking_details = Booking.objects.filter(name=f_name+ ' '+s_name)
        return render(request, 'products/booking_check.html', {'booking_details': booking_details, 'booking_cart_items': booking_cart_items})
    

class AllStock(TemplateView):
    template_name = "stock_control.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cables'] = CableProduct.objects.all()
        context['routers'] = RouterProduct.objects.all()
        return context

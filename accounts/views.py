from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, CreateView
from .models import Profile
from django.contrib.auth import login, update_session_auth_hash
from django.contrib.auth.models import Group
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy
from cart.models import BookingCartItem
from shop.models import Booking, CableProduct, RouterProduct
from order.models import Order, OrderItem
from network_speed.models import SpeedTestResult
from django.http import HttpResponseForbidden
from django.contrib import messages
from cart.models import Cart
from .forms import ProfileEditForm
from django.shortcuts import redirect

@login_required
def profile_detail(request, pk):
    profile = get_object_or_404(Profile, id=pk)

    if profile.user != request.user:
        return HttpResponseForbidden("You are not allowed to view this profile.")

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
    
    booking_details = Booking.objects.filter(name=f_name + ' ' + s_name)
    speed_test_results = SpeedTestResult.objects.filter(user=request.user).order_by('-timestamp')
    email = str(request.user.email)
    order = Order.objects.filter(emailAddress=email)

    return render(request, 'registration/profile.html', {
        'profile': profile,
        'booking_details': booking_details,
        'booking_cart_items': booking_cart_items,
        'order': order,
        "speed_test_results": speed_test_results
    })


def add_wishlist_cable(request, product_id):
    cable = CableProduct.objects.get(id=product_id)
    profile = Profile.objects.get(user=request.user)

    profile.cable_wishlist.add(cable)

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
    
    booking_details = Booking.objects.filter(name=f_name + ' ' + s_name)
    speed_test_results = SpeedTestResult.objects.filter(user=request.user).order_by('-timestamp')
    email = str(request.user.email)
    order = Order.objects.filter(emailAddress=email)

    return render(request, 'registration/profile.html', {
        'profile': profile,
        'booking_details': booking_details,
        'booking_cart_items': booking_cart_items,
        'order': order,
        "speed_test_results": speed_test_results
    })

def remove_wishlist_cable(request, product_id):
    cable = CableProduct.objects.get(id=product_id)
    profile = Profile.objects.get(user=request.user)

    profile.cable_wishlist.remove(cable)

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
    
    booking_details = Booking.objects.filter(name=f_name + ' ' + s_name)
    speed_test_results = SpeedTestResult.objects.filter(user=request.user).order_by('-timestamp')
    email = str(request.user.email)
    order = Order.objects.filter(emailAddress=email)

    return render(request, 'registration/profile.html', {
        'profile': profile,
        'booking_details': booking_details,
        'booking_cart_items': booking_cart_items,
        'order': order,
        "speed_test_results": speed_test_results
    })

def add_wishlist_router(request, product_id):
    router = RouterProduct.objects.get(id=product_id)
    profile = Profile.objects.get(user=request.user)

    profile.router_wishlist.add(router)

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
    
    booking_details = Booking.objects.filter(name=f_name + ' ' + s_name)
    speed_test_results = SpeedTestResult.objects.filter(user=request.user).order_by('-timestamp')
    email = str(request.user.email)
    order = Order.objects.filter(emailAddress=email)

    return render(request, 'registration/profile.html', {
        'profile': profile,
        'booking_details': booking_details,
        'booking_cart_items': booking_cart_items,
        'order': order,
        "speed_test_results": speed_test_results
    })
def remove_wishlist_router(request, product_id):
    router = RouterProduct.objects.get(id=product_id)
    profile = Profile.objects.get(user=request.user)

    profile.router_wishlist.remove(router)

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
    
    booking_details = Booking.objects.filter(name=f_name + ' ' + s_name)
    speed_test_results = SpeedTestResult.objects.filter(user=request.user).order_by('-timestamp')
    email = str(request.user.email)
    order = Order.objects.filter(emailAddress=email)

    return render(request, 'registration/profile.html', {
        'profile': profile,
        'booking_details': booking_details,
        'booking_cart_items': booking_cart_items,
        'order': order,
        "speed_test_results": speed_test_results
    })


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('shop:home')
    template_name = 'registration/signup.html'

    def form_valid(self, form):
        print("Form is valid")
        response = super().form_valid(form)
        print(f"User created: {self.object}")

        customer_group, created = Group.objects.get_or_create(name='Customer')
        self.object.groups.add(customer_group)

        login(self.request, self.object)

        messages.success(self.request, "Account created successfully!")
        return response

    def form_invalid(self, form):
        print("Form is invalid")
        print(form.errors)
        return super().form_invalid(form)
    

def edit_profile(request, pk):
    profile = Profile.objects.get(id=pk)

    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('shop:home')
        
    else:
        form = ProfileEditForm(instance=profile)

    return render(request, 'registration/edit_profile.html', {'form':form})

def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user) 
            messages.success(request, 'Your password was successfully updated!')
            return redirect('change_password')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'accounts/edit_password.html', {
        'form': form
    })
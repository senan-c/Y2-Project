from django.shortcuts import redirect, render, get_object_or_404
from shop.models import CableProduct, RouterProduct, Booking
from .models import Cart, CableCartItem, RouterCartItem, BookingCartItem
from django.core.exceptions import ObjectDoesNotExist
import stripe
from django.conf import settings
from django.urls import reverse
from vouchers.models import Voucher
from vouchers.forms import VoucherApplyForm
from decimal import Decimal


def _cart_id(request):
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart

def add_cart_cable(request, product_id):
    cable = CableProduct.objects.get(id=product_id)
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
    except Cart.DoesNotExist: 
        cart = Cart.objects.create(cart_id=_cart_id(request))
        cart.save()
    try:
        cart_item = CableCartItem.objects.get(product=cable, cart=cart)
        if (cart_item.quantity < cart_item.product.stock):
            cart_item.quantity +=1
        cart_item.save()
    except CableCartItem.DoesNotExist:
        cart_item = CableCartItem.objects.create(product=cable, quantity=1,cart=cart)
    return redirect('cart:cart_detail') 


def add_cart_router(request, product_id):
    router = RouterProduct.objects.get(id=product_id)
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
    except Cart.DoesNotExist: 
        cart = Cart.objects.create(cart_id=_cart_id(request))
        cart.save()
    try:
        cart_item = RouterCartItem.objects.get(product=router, cart=cart)
        if (cart_item.quantity < cart_item.product.stock):
            cart_item.quantity +=1
        cart_item.save()
    except RouterCartItem.DoesNotExist:
        cart_item = RouterCartItem.objects.create(product=router, quantity=1,cart=cart)
    return redirect('cart:cart_detail')


def add_cart_booking(request, product_id):
    booking = Booking.objects.get(id=product_id)
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
    except Cart.DoesNotExist: 
        cart = Cart.objects.create(cart_id=_cart_id(request))
        cart.save()
    try:
        cart_item = BookingCartItem.objects.get(product=booking, cart=cart)
        if (cart_item.quantity < cart_item.product.stock):
            cart_item.quantity +=1
        cart_item.save()
    except BookingCartItem.DoesNotExist:
        cart_item = BookingCartItem.objects.create(product=booking, quantity=1,cart=cart)
    return redirect('cart:cart_detail') 


def cart_detail(request, total=0, counter=0, cable_cart_items=None, router_cart_items=None, booking_cart_items=None):
    discount = 0
    new_total = 0
    voucher = None

    cart = request.session.get('cart', {})
    cart_total = request.GET.get('cart_total')
    voucher_id = request.GET.get('voucher_id')

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cable_cart_items = CableCartItem.objects.filter(cart=cart, active=True)
        router_cart_items = RouterCartItem.objects.filter(cart=cart, active=True)
        booking_cart_items = BookingCartItem.objects.filter(cart=cart, active=True)

        for cart_item in cable_cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            counter += cart_item.quantity

        for cart_item in router_cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            counter += cart_item.quantity

        for cart_item in booking_cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            counter += cart_item.quantity
    except ObjectDoesNotExist:
        pass

    if voucher_id:
        try:
            voucher = get_object_or_404(Voucher, id=voucher_id)
            if voucher:
                discount = (total * (voucher.discount / Decimal('100')))
                new_total = total - discount
        except ObjectDoesNotExist:
            voucher = None
            discount = 0
            new_total = total

    stripe.api_key = settings.STRIPE_SECRET_KEY
    stripe_total = int((new_total if voucher else total) * 100)
    description = 'Online Shop - New Order'
    voucher_apply_form = VoucherApplyForm()

    if request.method == 'POST':
        try:
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': 'eur',
                        'product_data': {
                            'name': 'Order from Network Solutions',
                        },
                        'unit_amount': stripe_total,
                    },
                    'quantity': 1,
                }],
                mode='payment',
                billing_address_collection='required',
                shipping_address_collection={},
                payment_intent_data={'description': description},
                success_url=request.build_absolute_uri(reverse('shop:all_products')) + 
                            f"?session_id={{CHECKOUT_SESSION_ID}}&voucher_id={voucher_id}&cart_total={total}",
                cancel_url=request.build_absolute_uri(reverse('cart:cart_detail')),
            )
            return redirect(checkout_session.url, code=303)
        except Exception as e:
            return render(request, 'cart.html', {
                'cable_cart_items': cable_cart_items,
                'router_cart_items': router_cart_items,
                'booking_cart_items': booking_cart_items,
                'total': total,
                'counter': counter,
                'error': str(e),
            })

    return render(request, 'cart.html', {
        'cable_cart_items': cable_cart_items,
        'router_cart_items': router_cart_items,
        'booking_cart_items': booking_cart_items,
        'total': total,
        'counter': counter,
        'voucher_apply_form': voucher_apply_form,
        'new_total': new_total if voucher else total,
        'voucher': voucher,
        'discount': discount
    })


def cable_cart_remove(request, product_id):
    cart= Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(CableProduct, id=product_id)
    cart_item = CableCartItem.objects.get(product=product, cart=cart)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart:cart_detail')

def router_cart_remove(request, product_id):
    cart= Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(RouterProduct, id=product_id)
    cart_item = RouterCartItem.objects.get(product=product, cart=cart)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart:cart_detail')

def cable_full_remove(request, product_id):
    cart = Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(CableProduct, id=product_id)
    cart_item = CableCartItem.objects.get(product=product, cart=cart)
    cart_item.delete()
    return redirect('cart:cart_detail')

def router_full_remove(request, product_id):
    cart = Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(RouterProduct, id=product_id)
    cart_item = RouterCartItem.objects.get(product=product, cart=cart)
    cart_item.delete()
    return redirect('cart:cart_detail')

def booking_full_remove(request, product_id):
    cart = Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(Booking, id=product_id)
    cart_item = BookingCartItem.objects.get(product=product, cart=cart)
    cart_item.delete()
    return redirect('cart:cart_detail')

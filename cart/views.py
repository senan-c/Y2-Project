from django.shortcuts import redirect, render, get_object_or_404
from shop.models import CableProduct, RouterProduct
from .models import Cart, CableCartItem, RouterCartItem
from django.core.exceptions import ObjectDoesNotExist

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


def cart_detail(request, total=0, counter=0, cable_cart_items = None, router_cart_items = None):
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cable_cart_items = CableCartItem.objects.filter(cart=cart, active=True)
        router_cart_items = RouterCartItem.objects.filter(cart=cart, active=True)
        for cart_item in cable_cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            counter += cart_item.quantity

        for cart_item in router_cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            counter += cart_item.quantity
    except ObjectDoesNotExist:
        pass
    return render(request, 'cart.html', 
                    {'cable_cart_items':cable_cart_items,
                    'router_cart_items':router_cart_items,
                    'total':total, 
                    'counter':counter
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

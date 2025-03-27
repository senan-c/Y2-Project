from .models import Cart, CableCartItem, RouterCartItem, BookingCartItem
from .views import _cart_id

def counter(request):
    item_count = 0 
    if 'admin' in request.path:
        return {}
    else:
        try:
            cart = Cart.objects.filter(cart_id=_cart_id(request))
            cable_cart_items = CableCartItem.objects.all().filter(cart=cart[:1])
            router_cart_items = RouterCartItem.objects.all().filter(cart=cart[:1])
            booking_cart_items = BookingCartItem.objects.all().filter(cart=cart[:1])
            for cart_item in cable_cart_items:
                item_count += cart_item.quantity

            for cart_item in router_cart_items:
                item_count += cart_item.quantity
            
            for cart_item in booking_cart_items:
                item_count += 1

        except Cart.DoesNotExist:
            item_count = 0 
    return {'item_count':item_count}

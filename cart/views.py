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
from order.models import Order, OrderItem
from stripe import StripeError
from django.core.mail import send_mail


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
    voucher_id = 0
    new_total = 0
    voucher = None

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

    try:
        voucher_id = request.session.get('voucher_id')
        voucher = Voucher.objects.get(id=voucher_id)
        if voucher != None:
            discount = (total*(voucher.discount/Decimal('100')))
            new_total = (total - discount)
            stripe_total = int(new_total * 100)
    except:
        ObjectDoesNotExist
        pass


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
                success_url=request.build_absolute_uri(reverse('cart:new_order'))+ f"?session_id={{CHECKOUT_SESSION_ID}}&voucher_id={voucher_id}&cart_total={total}",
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
        'new_total': new_total,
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

def empty_cart(request):
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = Cart.objects.filter(cart_id=cart)
        cart_items.delete()  
        cart.delete()
        return redirect('shop:all_products')
    except Cart.DoesNotExist:
        print(f"Cart does not exist")
        pass
    return redirect('cart:cart_detail')

def create_order(request):
    voucher = True
    try:
        session_id = request.GET.get('session_id')
        cart_total = request.GET.get('cart_total')
        voucher_id = request.GET.get('voucher_id')

        if not session_id:
            raise ValueError("Session ID not found.")
        
        if voucher_id == None:
            voucher = None

        try:
            session = stripe.checkout.Session.retrieve(session_id)
        except StripeError as e:
            return redirect("shop:all_products") 

        customer_details = session.customer_details
        if not customer_details or not customer_details.address:
            raise ValueError("Missing information in the Stripe session.")

        billing_address = customer_details.address
        billing_name = customer_details.name
        shipping_address = customer_details.address
        shipping_name = customer_details.name

        try:
            order_details = Order.objects.create(
                token=session.id,
                total=session.amount_total / 100,
                emailAddress=customer_details.email,
                billingName=billing_name,
                billingAddress1=billing_address.line1,
                billingCity=billing_address.city,
                billingPostcode=billing_address.postal_code,
                billingCountry=billing_address.country,
                shippingName=shipping_name,
                shippingAddress1=shipping_address.line1, 
                shippingCity=shipping_address.city, 
                shippingPostcode=shipping_address.postal_code,
                shippingCountry=shipping_address.country,
            )
            order_details.save()
        except Exception as e: 
            print(f"Error: {e}")
            return redirect("shop:all_products") 

        try:
            cart = Cart.objects.get(cart_id=_cart_id(request))
            print(f"Cart: {cart}")
            cable_cart_items = CableCartItem.objects.filter(cart=cart, active=True)
            router_cart_items = RouterCartItem.objects.filter(cart=cart, active=True)
            booking_cart_items = BookingCartItem.objects.filter(cart=cart, active=True)
            cart_items = list(cable_cart_items) + list(router_cart_items) + list(booking_cart_items)
            print(f"Cart items: {cart_items}")
        except ObjectDoesNotExist:
            return redirect("shop:all_products")  
        except Exception as e:
            print(f"Error: {e}")
            return redirect("shop:all_products")  

        if voucher != None and voucher != True:
            voucher = get_object_or_404(Voucher, id=voucher_id)

        if voucher != None and voucher != True:
            order_details.voucher = voucher
            cart_total = Decimal(cart_total)
            order_details.discount = cart_total*(voucher.discount/Decimal('100'))
            order_details.total = (cart_total-order_details.discount)
            order_details.save()

        for item in cart_items:
            print(f"Voucher: {voucher}")
            try:
                if item.type != "Booking":
                    oi = OrderItem.objects.create(
                        product=item.product.name,
                        quantity=item.quantity,
                        price=item.product.price,
                        order=order_details,
                        type=item.type
                    )
                    print(f"oi: {oi}")
                    oi.save()

                else:
                    oi = OrderItem.objects.create(
                        product='Booking - ' + item.product.name + 'item',
                        quantity=item.quantity,
                        price=item.product.price,
                        order=order_details,
                        type=item.type
                    )
                    print(f"oi: {oi}")
                    oi.save()

                if item.type == "Cable":
                    cable = CableProduct.objects.get(id=item.product.id)
                    cable.stock = int(item.product.stock - item.quantity)
                    cable.save()

                elif item.type == "Router":
                    router = RouterProduct.objects.get(id=item.product.id)
                    router.stock = int(item.product.stock - item.quantity)
                    router.save()

                elif item.type == "Booking":
                    print(f"Booking ID: {item.product.id}")
                    booking = Booking.objects.get(id=item.product.id)
                    booking.status = str("Paid")
                    booking.save()

                if voucher != None and voucher != True:
                    discount = (oi.price*(voucher.discount/Decimal('100')))
                    oi.price = (oi.price - discount)
                    voucher_id = 0

                oi.save()

                request.session['voucher_id'] = None
                send_email(request, order_details)
                empty_cart(request)
            except Exception as e:
                print(f"Error: {e}")
                return redirect('shop:all_products')  
        return redirect('order:order_complete', order_details.id)
    
    except ValueError as ve:
        print(f"Error: {ve}")
        print(f"voucher_id: {voucher_id}")
        print(f"voucher: {voucher}")
        return redirect("shop:all_products")  

    except StripeError as se:
        print(f"Stripe Error: {se}")
        return redirect("shop:all_products") 

    except Exception as e:
        print(f"voucher_id: {voucher_id}")
        print(f"voucher: {voucher}")
        print(f"Unexpected error: {e}")
        return redirect("shop:all_products")


def send_email(request, order_id):
    try:
        send_mail(
            'Your order',
            'Thank you for your order!',
            'no-reply@networksolutions.ie',
            ['p@c.ie'],
            fail_silently=False,
            html_message=f"<p>Dear {request.user.username},</p><p>Thank you for your order. Your order number is {order_id.id}</p><p><a href='http://localhost:8080/order/{order_id.id}'>View your Order</a></p>"
        )
    except Exception as e:
        print(f"Email failed: {e}")

    
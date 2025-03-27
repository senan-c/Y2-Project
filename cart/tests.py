from django.test import TestCase

# Create your tests here.

from django.test import TestCase, Client
from django.urls import reverse
from shop.models import CableProduct, RouterProduct, Booking, Category
from cart.models import Cart, CableCartItem, RouterCartItem, BookingCartItem

class CartViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.cable_product = CableProduct.objects.create(
            name='Test Cable',
            price=100.00,
            category = Category.objects.create(name='Ethernet'),
            max_speed=1000,
            max_bandwidth=500,
            shielding='F/UTP',
            official_standard=True,
            img= 'test.jpg',
            stock = 10
        )
        self.router_product = RouterProduct.objects.create(
            name= 'Test Router',
            price= 100.00,
            connectivity_type= 'Wi-Fi',
            num_of_ports= 5,
            transfer_rate= '2000 megabits per second',
            frequency_band= '100 11 AB',
            lan_port_bandwidth= 5,
            max_upstream_rate= '2000 megabits per second',
            security_protocol= 'WPA2 or higher',
            frequency= 5,
            operate_system= 'Custom Router OS',
            antenna_type= 'Fixed',
            img= 'test.jpg',
            stock= 10
        )
        self.booking = Booking.objects.create(
            name='Test Booking',
            booking_date='2024-03-01 12:00:00',
            location='Test Location',
            eircode='D4AB21',
            phone_number='1234567890'
        )
        self.cart = Cart.objects.create(cart_id="test_cart_id")

    def test_add_cart_cable(self):
        response = self.client.get(reverse('cart:add_cart_cable', args=[self.cable_product.id]))
        self.assertEqual(response.status_code, 302)
        cart_item = CableCartItem.objects.get(product=self.cable_product)
        self.assertEqual(cart_item.quantity, 1)

    def test_add_cart_router(self):
        response = self.client.get(reverse('cart:add_cart_router', args=[self.router_product.id]))
        self.assertEqual(response.status_code, 302)
        cart_item = RouterCartItem.objects.get(product=self.router_product)
        self.assertEqual(cart_item.quantity, 1)

    def test_add_cart_booking(self):
        response = self.client.get(reverse('cart:add_cart_booking', args=[self.booking.id]))
        self.assertEqual(response.status_code, 302)
        cart_item = BookingCartItem.objects.get(product=self.booking)
        self.assertEqual(cart_item.quantity, 1)

    def test_cart_detail(self):
        CableCartItem.objects.create(product=self.cable_product, cart=self.cart, quantity=3, type="Cable", active=True)
        RouterCartItem.objects.create(product=self.router_product, cart=self.cart, quantity=3, type="Router", active=True)
        response = self.client.get(reverse('cart:cart_detail'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.cable_product.name)
        self.assertContains(response, self.router_product.name)

    def test_empty_cart(self):
        CableCartItem.objects.create(product=self.cable_product, cart=self.cart, quantity=1)
        RouterCartItem.objects.create(product=self.router_product, cart=self.cart, quantity=1)
        response = self.client.get(reverse('cart:empty_cart'))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(CableCartItem.objects.exists())
        self.assertFalse(RouterCartItem.objects.exists())
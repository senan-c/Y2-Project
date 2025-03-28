from django.test import TestCase
from django.urls import reverse
from django.utils.timezone import now
from .models import Order, OrderItem
from vouchers.models import Voucher
from datetime import datetime, timedelta

class OrderModelTest(TestCase):
    
    def setUp(self):
        self.voucher = Voucher.objects.create(
            code="DISCOUNT10",
            discount=10,
            valid_from=now(),  # Add this line
            valid_to=now() + timedelta(days=30),  # Example duration
            active=True
        )
        
        self.order = Order.objects.create(
            token='cs_test_a1hn3rlysg2PI1ug2LJWd6omVZGwayOetJeZyjavXxsPP1j9LaANtMjH8I',
            total=650.22,
            emailAddress='testEmail@testing.com',
            created=datetime.now(),
            billingName='Bill Rudd',
            billingAddress1='123 FakeStreet',
            billingCity='Dublin',
            billingPostcode='22',
            billingCountry='Ireland',
            shippingName='Bill Rudd',
            shippingAddress1='123 FakeStreet',
            shippingCity='Dublin',
            shippingPostcode='22',
            shippingCountry='Ireland',
            voucher=self.voucher,
            discount=20,
        )
        
        self.orderItem = OrderItem.objects.create(
                product='ASUS RT-AX52 (AX1800) Dual Band WiFi 6 Extendable Router',
                quantity=3,
                price=168.00,
                order=self.order,
                type='router'
            )
        
    def test_order_creation(self):
        self.assertEqual(self.order.token, 'cs_test_a1hn3rlysg2PI1ug2LJWd6omVZGwayOetJeZyjavXxsPP1j9LaANtMjH8I')
        self.assertEqual(self.order.total, 650.22)
        self.assertEqual(self.order.emailAddress, 'testEmail@testing.com')
        self.assertEqual(self.order.billingName, 'Bill Rudd')
        self.assertEqual(self.order.billingAddress1, '123 FakeStreet')
        self.assertEqual(self.order.billingCity, 'Dublin')
        self.assertEqual(self.order.billingPostcode, '22')
        self.assertEqual(self.order.billingCountry, 'Ireland')
        self.assertEqual(self.order.shippingName, 'Bill Rudd')
        self.assertEqual(self.order.shippingAddress1, '123 FakeStreet')
        self.assertEqual(self.order.shippingCity, 'Dublin')
        self.assertEqual(self.order.shippingPostcode, '22')
        self.assertEqual(self.order.shippingCountry, 'Ireland')
        self.assertEqual(self.order.voucher, self.voucher)
        self.assertEqual(self.order.discount, 20)

    def test_order_string_representation(self):
        expected_string = f'Order {self.order.id} - {self.order.emailAddress}'
        self.assertEqual(str(self.order), expected_string)

    def test_order_discount(self):
        expected_total = 650.22 - 20
        self.assertEqual(self.order.total - self.order.discount, expected_total)

    def test_order_without_voucher(self):
        order_without_voucher = Order.objects.create(
            token='cs_test_2',
            total=500.00,
            emailAddress='no_voucher@test.com',
            created=datetime.now(),
            billingName='No Voucher',
            billingAddress1='456 RealStreet',
            billingCity='Galway',
            billingPostcode='99',
            billingCountry='Ireland',
            shippingName='No Voucher',
            shippingAddress1='456 RealStreet',
            shippingCity='Galway',
            shippingPostcode='99',
            shippingCountry='Ireland',
            discount=0,
        )
        self.assertEqual(order_without_voucher.voucher, None)
        self.assertEqual(order_without_voucher.discount, 0)
        self.assertEqual(order_without_voucher.total, 500.00)
        
    def test_order_item_creation(self):
        self.assertEqual(self.orderItem.product, 'ASUS RT-AX52 (AX1800) Dual Band WiFi 6 Extendable Router')
        self.assertEqual(self.orderItem.quantity, 3)
        self.assertEqual(self.orderItem.price, 168.00)
        self.assertEqual(self.orderItem.order, self.order)
        self.assertEqual(self.orderItem.type, 'router')
from django.test import TestCase, SimpleTestCase
from django.urls import reverse
from .models import CableProduct, Booking, Category, RouterProduct


class CableProductTests(TestCase):
    def setUp(self):
        self.cable = CableProduct.objects.create(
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

    def test_cable_product(self):
        self.assertEqual(f'{self.cable.name}', 'Test Cable')
        self.assertEqual(self.cable.price, 100.00)
        self.assertEqual(f'{self.cable.category}', 'Ethernet')
        self.assertEqual(self.cable.max_speed, 1000)
        self.assertEqual(self.cable.max_bandwidth, 500)
        self.assertEqual(f'{self.cable.shielding}', 'F/UTP')
        self.assertEqual(f'{self.cable.img}', 'test.jpg')
        self.assertEqual(self.cable.stock, 10)
        self.assertTrue(self.cable.official_standard)

    def test_cable_detail_view(self):
        response = self.client.get(self.cable.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Cable')


class BookingTests(TestCase):
    def setUp(self):
        self.booking = Booking.objects.create(
            name='Test Booking',
            booking_date='2024-03-01 12:00:00',
            location='Test Location',
            eircode='D4AB21',
            phone_number='1234567890'
        )

    def test_booking(self):
        self.assertEqual(f'{self.booking.name}', 'Test Booking')
        self.assertEqual(f'{self.booking.booking_date}', '2024-03-01 12:00:00')
        self.assertEqual(f'{self.booking.location}', 'Test Location')
        self.assertEqual(f'{self.booking.eircode}', 'D4AB21')
        self.assertEqual(f'{self.booking.phone_number}', '1234567890')

    
class RouterProductTests(TestCase):
    def setUp(self):
        self.router = RouterProduct.objects.create(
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

    def test_router_product(self):
        self.assertEqual(f'{self.router.name}', 'Test Router')
        self.assertEqual(self.router.price, 100.00)
        self.assertEqual(f'{self.router.connectivity_type}', 'Wi-Fi')
        self.assertEqual(self.router.num_of_ports, 5)
        self.assertEqual(f'{self.router.transfer_rate}', '2000 megabits per second')
        self.assertEqual(f'{self.router.frequency_band}', '100 11 AB')
        self.assertEqual(self.router.lan_port_bandwidth, 5)
        self.assertEqual(f'{self.router.max_upstream_rate}', '2000 megabits per second')
        self.assertEqual(f'{self.router.security_protocol}', 'WPA2 or higher')
        self.assertEqual(self.router.frequency, 5)
        self.assertEqual(f'{self.router.operate_system}', 'Custom Router OS')
        self.assertEqual(f'{self.router.antenna_type}', 'Fixed')
        self.assertEqual(f'{self.router.img}', 'test.jpg')
        self.assertEqual(self.router.stock, 10)

    def test_router_detail_view(self):
        response = self.client.get(self.router.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Router')
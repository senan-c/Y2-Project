from django.test import TestCase, SimpleTestCase
from django.urls import reverse
from .models import CableProduct, Booking, Category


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
            img= 'test.jpg'
        )

    def test_cable_product(self):
        self.assertEqual(f'{self.cable.name}', 'Test Cable')
        self.assertEqual(self.cable.price, 100.00)
        self.assertEqual(f'{self.cable.category}', 'Ethernet')
        self.assertEqual(self.cable.max_speed, 1000)
        self.assertEqual(self.cable.max_bandwidth, 500)
        self.assertEqual(f'{self.cable.shielding}', 'F/UTP')
        self.assertEqual(f'{self.cable.img}', 'test.jpg')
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

    

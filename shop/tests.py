from django.test import TestCase, SimpleTestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import CableProduct, Booking, Category, RouterProduct, CableReview, RouterReview


class CableProductTests(TestCase):
    def setUp(self):
        self.cable = CableProduct.objects.create(
            name='Test Cable',
            price=100.00,
            category=Category.objects.create(name='Ethernet'),
            max_speed=1000,
            max_bandwidth=500,
            shielding='F/UTP',
            official_standard=True,
            img='test.jpg',
            stock=10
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


class RouterProductTests(TestCase):
    def setUp(self):
        self.router = RouterProduct.objects.create(
            name='Test Router',
            price=100.00,
            connectivity_type='Wi-Fi',
            num_of_ports=5,
            transfer_rate='2000 Mbps',
            frequency_band='2.4 GHz',
            lan_port_bandwidth=1000,
            max_upstream_rate='2000 Mbps',
            security_protocol='WPA2',
            frequency=5,
            operate_system='Custom OS',
            antenna_type='Fixed',
            img='test.jpg',
            stock=10
        )

    def test_router_product(self):
        self.assertEqual(f'{self.router.name}', 'Test Router')
        self.assertEqual(self.router.price, 100.00)
        self.assertEqual(f'{self.router.connectivity_type}', 'Wi-Fi')
        self.assertEqual(self.router.num_of_ports, 5)
        self.assertEqual(f'{self.router.transfer_rate}', '2000 Mbps')
        self.assertEqual(f'{self.router.frequency_band}', '2.4 GHz')
        self.assertEqual(self.router.lan_port_bandwidth, 1000)
        self.assertEqual(f'{self.router.max_upstream_rate}', '2000 Mbps')
        self.assertEqual(f'{self.router.security_protocol}', 'WPA2')
        self.assertEqual(self.router.frequency, 5)
        self.assertEqual(f'{self.router.operate_system}', 'Custom OS')
        self.assertEqual(f'{self.router.antenna_type}', 'Fixed')
        self.assertEqual(f'{self.router.img}', 'test.jpg')
        self.assertEqual(self.router.stock, 10)

    def test_router_detail_view(self):
        response = self.client.get(self.router.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Router')


class BookingTests(TestCase):
    def setUp(self):
        self.booking = Booking.objects.create(
            name='Test Booking',
            booking_date='2024-03-01',
            booking_time='12:00:00',
            location='Test Location',
            eircode='D4AB21',
            phone_number='1234567890'
        )

    def test_booking_creation(self):
        self.assertEqual(f'{self.booking.name}', 'Test Booking')
        self.assertEqual(f'{self.booking.booking_date}', '2024-03-01')
        self.assertEqual(f'{self.booking.booking_time}', '12:00:00')
        self.assertEqual(f'{self.booking.location}', 'Test Location')
        self.assertEqual(f'{self.booking.eircode}', 'D4AB21')
        self.assertEqual(f'{self.booking.phone_number}', '1234567890')


class CableReviewTests(TestCase):
    def setUp(self):
        self.cable = CableProduct.objects.create(
            name='Test Cable',
            price=100.00,
            category=Category.objects.create(name='Ethernet'),
            max_speed=1000,
            max_bandwidth=500,
            shielding='F/UTP',
            official_standard=True,
            img='test.jpg',
            stock=10
        )
        self.user = get_user_model().objects.create_user(username='testuser', password='password123')
        self.review = CableReview.objects.create(
            cable=self.cable,
            review='Great cable!',
            rating=5,
            user=self.user
        )

    def test_cable_review_creation(self):
        self.assertEqual(self.review.review, 'Great cable!')
        self.assertEqual(self.review.rating, 5)
        self.assertEqual(self.review.user.username, 'testuser')

    def test_cable_review_display(self):
        response = self.client.get(self.cable.get_absolute_url())
        self.assertContains(response, 'Great cable!')
        self.assertContains(response, '<img class="stars" src="/static/images/5-stars.png">', html=True)

    def test_cable_review_deletion(self):
        self.review.delete()
        self.assertEqual(CableReview.objects.count(), 0)


class RouterReviewTests(TestCase):
    def setUp(self):
        self.router = RouterProduct.objects.create(
            name='Test Router',
            price=100.00,
            connectivity_type='Wi-Fi',
            num_of_ports=5,
            transfer_rate='2000 Mbps',
            frequency_band='2.4 GHz',
            lan_port_bandwidth=1000,
            max_upstream_rate='2000 Mbps',
            security_protocol='WPA2',
            frequency=5,
            operate_system='Custom OS',
            antenna_type='Fixed',
            img='test.jpg',
            stock=10
        )
        self.user = get_user_model().objects.create_user(username='testuser', password='password123')
        self.review = RouterReview.objects.create(
            router=self.router,
            review='Excellent router!',
            rating=4,
            user=self.user
        )

    def test_router_review_creation(self):
        self.assertEqual(self.review.review, 'Excellent router!')
        self.assertEqual(self.review.rating, 4)
        self.assertEqual(self.review.user.username, 'testuser')

    def test_router_review_display(self):
        response = self.client.get(self.router.get_absolute_url())
        self.assertContains(response, 'Excellent router!')
        self.assertContains(response, '4 ★')

    def test_router_review_deletion(self):
        self.review.delete()
        self.assertEqual(RouterReview.objects.count(), 0)


class AuthenticationTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='password123'
        )

    def test_login(self):
        response = self.client.post(reverse('login'), {'username': 'testuser', 'password': 'password123'})
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('shop:home'))

    def test_logout(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('shop:home'))
        self.assertFalse('_auth_user_id' in self.client.session)
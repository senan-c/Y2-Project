from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from unittest.mock import patch
from .models import SpeedTestResult
from shop.models import CableProduct

class SpeedTestResultModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='testuser', password='password123')
        self.speed_test_result = SpeedTestResult.objects.create(
            user=self.user,
            download_speed=100.5,
            upload_speed=50.2,
            ping=10.1,
            server_name='Test Server',
            server_country='Test Country'
        )

    def test_speed_test_result_creation(self):
        self.assertEqual(self.speed_test_result.user.username, 'testuser')
        self.assertEqual(self.speed_test_result.download_speed, 100.5)
        self.assertEqual(self.speed_test_result.upload_speed, 50.2)
        self.assertEqual(self.speed_test_result.ping, 10.1)
        self.assertEqual(self.speed_test_result.server_name, 'Test Server')
        self.assertEqual(self.speed_test_result.server_country, 'Test Country')

    def test_speed_test_result_str(self):
        self.assertEqual(
            str(self.speed_test_result),
            f"Speed Test Result for testuser on {self.speed_test_result.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
        )

class SpeedTestViewTests(TestCase):
    def test_speedtest_view_get(self):
        response = self.client.get(reverse('network_speed:speedtest'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'network_test.html')

class RunSpeedTestViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='testuser', password='password123')
        self.client.login(username='testuser', password='password123')

    @patch('network_speed.views.speedtest.Speedtest')
    def test_run_speedtest(self, MockSpeedtest):
        mock_speedtest = MockSpeedtest.return_value
        mock_speedtest.download.return_value = 100_000_000  # 100 Mbps
        mock_speedtest.upload.return_value = 50_000_000  # 50 Mbps
        mock_speedtest.results.ping = 10.1

        response = self.client.get(reverse('network_speed:run_speedtest'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('download', response.json())
        self.assertIn('upload', response.json())
        self.assertIn('ping', response.json())

class RecommendCableViewTests(TestCase):
    def setUp(self):
        self.cable = CableProduct.objects.create(
            name='Test Cable',
            max_speed=200,
            max_bandwidth=500,
            shielding='F/UTP',
            price=50.00,
            img='test.jpg',
            official_standard=True  # Add this field
        )

    def test_recommend_cable(self):
        response = self.client.get(reverse('network_speed:recommend_cable'), {'download': 150})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['name'], 'Test Cable')
        self.assertEqual(response.json()['max_speed'], 200)

class SpeedTestErrorHandlingTests(TestCase):
    @patch('network_speed.views.speedtest.Speedtest')
    def test_speedtest_view_server_error(self, MockSpeedtest):
        MockSpeedtest.side_effect = Exception("Test Error")
        response = self.client.get(reverse('network_speed:speedtest'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An unexpected error occurred")

class AuthenticationTests(TestCase):
    def test_run_speedtest_requires_login(self):
        response = self.client.get(reverse('network_speed:run_speedtest'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
        self.assertIn('/accounts/login/', response.url)

class PerformanceTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='testuser', password='password123')
        self.client.login(username='testuser', password='password123')

    @patch('network_speed.views.speedtest.Speedtest')
    def test_run_speedtest_high_speed(self, MockSpeedtest):
        mock_speedtest = MockSpeedtest.return_value
        mock_speedtest.download.return_value = 1_000_000_000  # 1 Gbps
        mock_speedtest.upload.return_value = 500_000_000  # 500 Mbps
        mock_speedtest.results.ping = 5.0

        response = self.client.get(reverse('network_speed:run_speedtest'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['download'], 1000.0)  # Mbps
        self.assertEqual(response.json()['upload'], 500.0)  # Mbps

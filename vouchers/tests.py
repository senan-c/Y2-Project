from django.test import TestCase
from django.urls import reverse
from .models import Voucher
from django.utils.timezone import now
from datetime import datetime, timedelta

class VoucherModelTest(TestCase):
    
    def setUp(self):
            self.voucher = Voucher.objects.create(
            code="DISCOUNT10",
            discount=10,
            valid_from=now(),  
            valid_to=now() + timedelta(days=30),  
            active=True
        )
            
    def test_voucher_creation(self):
        self.assertEqual(self.voucher.code, "DISCOUNT10")
        self.assertEqual(self.voucher.discount, 10)
        self.assertTrue(self.voucher.active)
        self.assertTrue(self.voucher.valid_to > self.voucher.valid_from)


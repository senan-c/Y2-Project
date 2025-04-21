from django.test import TestCase
from django.urls import reverse
from .models import Voucher
from django.utils.timezone import now
from datetime import datetime, timedelta
from .forms import VoucherApplyForm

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

class VoucherStrMethodTest(TestCase):
    def test_voucher_str(self):
        voucher = Voucher.objects.create(
            code="DISCOUNT10",
            discount=10,
            valid_from=now(),
            valid_to=now() + timedelta(days=30),
            active=True
        )
        self.assertEqual(str(voucher), "DISCOUNT10")

class InactiveVoucherTests(TestCase):
    def setUp(self):
        self.inactive_voucher = Voucher.objects.create(
            code="INACTIVE",
            discount=10,
            valid_from=now(),
            valid_to=now() + timedelta(days=30),
            active=False
        )

    def test_inactive_voucher_application(self):
        response = self.client.post(reverse('vouchers:apply'), {'code': 'INACTIVE'})
        self.assertEqual(response.status_code, 302)  # Redirect to cart detail
        self.assertIsNone(self.client.session.get('voucher_id'))

class ExpiredVoucherTests(TestCase):
    def setUp(self):
        self.expired_voucher = Voucher.objects.create(
            code="EXPIRED",
            discount=10,
            valid_from=now() - timedelta(days=30),
            valid_to=now() - timedelta(days=1),
            active=True
        )

    def test_expired_voucher_application(self):
        response = self.client.post(reverse('vouchers:apply'), {'code': 'EXPIRED'})
        self.assertEqual(response.status_code, 302)  # Redirect to cart detail
        self.assertIsNone(self.client.session.get('voucher_id'))

class VoucherApplyFormTests(TestCase):
    def test_valid_form(self):
        form = VoucherApplyForm(data={'code': 'DISCOUNT10'})
        self.assertTrue(form.is_valid())

    def test_invalid_form(self):
        form = VoucherApplyForm(data={'code': ''})  # Empty code
        self.assertFalse(form.is_valid())

class VoucherRemoveViewTests(TestCase):
    def setUp(self):
        self.voucher = Voucher.objects.create(
            code="DISCOUNT10",
            discount=10,
            valid_from=now(),
            valid_to=now() + timedelta(days=30),
            active=True
        )
        self.client.session['voucher_id'] = self.voucher.id

    def test_voucher_removal(self):
        response = self.client.post(reverse('vouchers:remove'))
        self.assertEqual(response.status_code, 302)  # Redirect to cart detail
        self.assertIsNone(self.client.session.get('voucher_id'))

class VoucherApplyViewTests(TestCase):
    def setUp(self):
        self.voucher = Voucher.objects.create(
            code="DISCOUNT10",
            discount=10,
            valid_from=now(),
            valid_to=now() + timedelta(days=30),
            active=True
        )

    def test_valid_voucher_application(self):
        response = self.client.post(reverse('vouchers:apply'), {'code': 'DISCOUNT10'})
        self.assertEqual(response.status_code, 302)  # Redirect to cart detail
        self.assertEqual(self.client.session['voucher_id'], self.voucher.id)

    def test_invalid_voucher_application(self):
        response = self.client.post(reverse('vouchers:apply'), {'code': 'INVALID'})
        self.assertEqual(response.status_code, 302)  # Redirect to cart detail
        self.assertIsNone(self.client.session.get('voucher_id'))



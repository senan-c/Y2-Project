from django.test import TestCase
from django.contrib.auth import get_user_model

class CustomUserTestCase(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            email= 'testuser@gmail.com',
            password='testpassword',
            date_of_birth='2004-01-01'
        )

    def test_create_user(self):
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'testuser@gmail.com')
        self.assertEqual(self.user.date_of_birth, '2004-01-01')
        self.assertTrue(self.user.check_password('testpassword'))

    def test_create_superuser(self):
        self.superuser = get_user_model().objects.create_superuser(
            username='suser',
            email='suser@s.com',
            password='spassword'
        )
        self.assertEqual(self.superuser.username, 'suser')
        self.assertEqual(self.superuser.email, 'suser@s.com')
        self.assertTrue(self.superuser.check_password('spassword'))
        self.assertTrue(self.superuser.is_staff)
        self.assertTrue(self.superuser.is_superuser)
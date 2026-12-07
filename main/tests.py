from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Customer


class PublicPageTests(TestCase):
    def test_homepage_renders(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Because your little one deserves')
        self.assertContains(response, 'how-it-works')

    def test_customer_auth_pages_render(self):
        login_response = self.client.get('/login/')
        register_response = self.client.get('/register/')

        self.assertEqual(login_response.status_code, 200)
        self.assertContains(login_response, 'Sign in to your')
        self.assertEqual(register_response.status_code, 200)
        self.assertContains(register_response, 'Join the')


class CustomerDashboardTests(TestCase):
    def setUp(self):
        self.email = 'family@example.com'
        self.password = 'FamilyPass123!'
        self.user = User.objects.create_user(
            username=self.email,
            email=self.email,
            password=self.password,
            first_name='Jamie',
        )
        self.customer = Customer.objects.create(
            user=self.user,
            first_name='Jamie',
            last_name='Taylor',
            email=self.email,
            phone='9876543210',
            address='12 Garden Lane',
            city='Ahmedabad',
            state='Gujarat',
            pincode='380001',
        )

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('customer_dashboard'))

        self.assertRedirects(
            response,
            f"{reverse('customer_login')}?next={reverse('customer_dashboard')}",
        )

    def test_login_redirects_to_personal_dashboard(self):
        response = self.client.post(reverse('customer_login'), {
            'email': self.email,
            'password': self.password,
        })

        self.assertRedirects(response, reverse('customer_dashboard'))
        dashboard = self.client.get(reverse('customer_dashboard'))
        self.assertContains(dashboard, 'Welcome back')
        self.assertContains(dashboard, self.customer.city)
        self.assertContains(dashboard, self.email)

    def test_registration_returns_to_sign_in(self):
        response = self.client.post(reverse('customer_register'), {
            'first_name': 'Alex',
            'last_name': 'Morgan',
            'email': 'alex@example.com',
            'phone': '9876501234',
            'address': '4 Rose Street',
            'city': 'Surat',
            'state': 'Gujarat',
            'pincode': '395003',
            'password': 'AnotherPass123!',
            'confirm_password': 'AnotherPass123!',
        })

        self.assertRedirects(response, reverse('customer_login'))

    def test_registration_shows_duplicate_email_error(self):
        response = self.client.post(reverse('customer_register'), {
            'first_name': 'Alex',
            'last_name': 'Morgan',
            'email': self.email.upper(),
            'phone': '9876501234',
            'address': '4 Rose Street',
            'city': 'Surat',
            'state': 'Gujarat',
            'pincode': '395003',
            'password': 'AnotherPass123!',
            'confirm_password': 'AnotherPass123!',
        })

        self.assertContains(response, 'This email address is already registered.')

    def test_registration_shows_duplicate_mobile_error(self):
        response = self.client.post(reverse('customer_register'), {
            'first_name': 'Alex',
            'last_name': 'Morgan',
            'email': 'alex@example.com',
            'phone': self.customer.phone,
            'address': '4 Rose Street',
            'city': 'Surat',
            'state': 'Gujarat',
            'pincode': '395003',
            'password': 'AnotherPass123!',
            'confirm_password': 'AnotherPass123!',
        })

        self.assertContains(response, 'This mobile number is already registered.')

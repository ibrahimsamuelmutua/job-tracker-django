from django.test import TestCase
from django.contrib.auth.models import User
from .models import Application

# Create your tests here.
class ApplicationModelTest(TestCase):
    def test_default_status_is_applied(self):
        user = User.objects.create_user(username='sam', password='pass12345')
        application = Application.objects.create(
            owner=user,
            company='Safaricom',
            role='Developer',
            date_applied='2026-12-01',
        )
        self.assertEqual(application.status, 'applied')



#Test to see if uses are able/ not to see each others data
class DashboardViewTest(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='sam', password='pass12345')
        self.user2 = User.objects.create_user(username='ann', password='pass12345')
        Application.objects.create(
            owner=self.user1,
            company='Safaricom',
            role='Developer',
            date_applied='2026-12-01',
        )

    def test_dashboard_requires_login(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)

    def test_user_sees_own_applications(self):
        self.client.login(username='sam', password='pass12345')
        response = self.client.get('/')
        self.assertContains(response, 'Safaricom')

    def test_user_cannot_see_others_applications(self):
        self.client.login(username='ann', password='pass12345')
        response = self.client.get('/')
        self.assertNotContains(response, 'Safaricom')

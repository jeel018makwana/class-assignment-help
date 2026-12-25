from django.test import TestCase
from django.urls import reverse

class PageTests(TestCase):
    def test_public_pages_open(self):
        names = ["home", "register", "login", "my_orders", "payments", "contact"]
        for name in names:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 200)
    def test_dashboard_needs_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)
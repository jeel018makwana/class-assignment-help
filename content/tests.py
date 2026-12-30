from django.test import TestCase
from django.urls import reverse

class PageTests(TestCase):
    def test_public_pages_open(self):
        names =[
            "home", "services", "pricing", "faqs", "contact", "register", "login", "my_orders", "submit_order", "payments",
        ]
        for name in names:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 200)

    def test_dashboard_opens(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)


    def test_home_page_links(self):
        response = self.client.get(reverse("home"))
        names = ["services", "pricing", "submit_order", "contact", "register", "login"]
        for name in names:
            self.assertContains(response, f'href="{reverse(name)}"')
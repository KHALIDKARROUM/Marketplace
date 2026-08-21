from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from item.models import Category, Item


class DashboardTests(TestCase):
    def test_authenticated_user_can_view_own_listings(self):
        user = User.objects.create_user("owner", password="secure-password")
        category = Category.objects.create(name="Home")
        Item.objects.create(category=category, name="Chair", price=Decimal("20.00"), create_by=user)
        self.client.login(username="owner", password="secure-password")
        response = self.client.get(reverse("dashboard:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Chair")

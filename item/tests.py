from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .forms import NewItemForm
from .models import Category, Item


class ListingTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("owner", password="secure-password")
        self.category = Category.objects.create(name="Home")
        self.item = Item.objects.create(
            category=self.category, name="Lamp", price=Decimal("42.00"), create_by=self.owner,
        )

    def test_delete_requires_post(self):
        self.client.login(username="owner", password="secure-password")
        response = self.client.get(reverse("item:delete", args=[self.item.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Item.objects.filter(pk=self.item.pk).exists())

    def test_listing_detail_renders(self):
        response = self.client.get(reverse("item:detail", args=[self.item.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lamp")

    def test_owner_can_delete_with_post(self):
        self.client.login(username="owner", password="secure-password")
        response = self.client.post(reverse("item:delete", args=[self.item.pk]))
        self.assertRedirects(response, reverse("dashboard:index"))
        self.assertFalse(Item.objects.filter(pk=self.item.pk).exists())

    def test_invalid_category_filter_is_rejected(self):
        response = self.client.get(reverse("item:items"), {"category": "not-a-number"})
        self.assertEqual(response.status_code, 400)

    def test_negative_price_is_rejected(self):
        form = NewItemForm(data={
            "category": self.category.pk, "name": "Bad price", "description": "", "price": "-1.00",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("price", form.errors)


class SeedDemoTests(TestCase):
    def test_adds_listings_once_with_existing_images(self):
        call_command("seed_demo", verbosity=0)
        call_command("seed_demo", verbosity=0)
        self.assertEqual(Item.objects.count(), 6)
        for item in Item.objects.all():
            self.assertTrue((Path(settings.MEDIA_ROOT) / item.image.name).is_file(), item.image.name)

    def test_demo_seller_cannot_sign_in(self):
        call_command("seed_demo", verbosity=0)
        self.assertFalse(User.objects.get(username="demo_seller").has_usable_password())

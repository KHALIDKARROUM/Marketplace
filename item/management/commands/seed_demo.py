from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from item.models import Category, Item

LISTINGS = [
    ("Home", "Brass desk lamp", "35.00", "brass-desk-lamp.png", "Adjustable desk lamp in brass."),
    ("Home", "Vintage sewing machine", "120.00", "vintage-sewing-machine.png", "Vintage sewing machine, nice as decoration."),
    ("Music", "Vintage record player", "95.00", "vintage-record-player.png", "Record player for a vinyl collection."),
    ("Clothing", "Utility jacket", "45.00", "utility-jacket.png", "Casual jacket with large pockets."),
    ("Toys", "Teddy bear", "12.00", "teddy-bear.png", "Soft teddy bear looking for a new home."),
    ("Toys", "Vintage toy truck", "28.00", "vintage-toy-truck.png", "Toy truck for children or collectors."),
]


class Command(BaseCommand):
    help = "Add sample listings when the marketplace is empty."

    @transaction.atomic
    def handle(self, *args, **options):
        if Item.objects.exists():
            self.stdout.write("Listings already exist, nothing added.")
            return

        # create_user without a password sets an unusable one, so nobody can sign in as this seller.
        users = get_user_model().objects
        seller = users.filter(username="demo_seller").first() or users.create_user("demo_seller")
        for category_name, name, price, image, description in LISTINGS:
            category, _ = Category.objects.get_or_create(name=category_name)
            Item.objects.create(
                category=category, name=name, price=Decimal(price), description=description,
                image=f"catalog_images/{image}", create_by=seller,
            )
        self.stdout.write(self.style.SUCCESS(f"Added {len(LISTINGS)} sample listings."))

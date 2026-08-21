from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from item.models import Category, Item
from .models import Conversation


class ConversationAccessTests(TestCase):
    def setUp(self):
        self.seller = User.objects.create_user("seller", password="secure-password")
        self.buyer = User.objects.create_user("buyer", password="secure-password")
        self.stranger = User.objects.create_user("stranger", password="secure-password")
        category = Category.objects.create(name="Books")
        item = Item.objects.create(category=category, name="Novel", price=Decimal("8.00"), create_by=self.seller)
        self.conversation = Conversation.objects.create(item=item)
        self.conversation.members.add(self.seller, self.buyer)

    def test_non_member_cannot_open_conversation(self):
        self.client.login(username="stranger", password="secure-password")
        response = self.client.get(reverse("conversation:detail", args=[self.conversation.pk]))
        self.assertEqual(response.status_code, 404)

    def test_member_can_view_conversation(self):
        self.client.login(username="buyer", password="secure-password")
        response = self.client.get(reverse("conversation:detail", args=[self.conversation.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Write a message")

    def test_member_can_send_message(self):
        self.client.login(username="buyer", password="secure-password")
        response = self.client.post(reverse("conversation:detail", args=[self.conversation.pk]), {"content": "Is this available?"})
        self.assertRedirects(response, reverse("conversation:detail", args=[self.conversation.pk]))
        message = self.conversation.message.get()
        self.assertEqual(message.create_by, self.buyer)
        self.assertEqual(message.content, "Is this available?")

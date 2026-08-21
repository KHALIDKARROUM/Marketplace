from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class SignupTests(TestCase):
    def test_home_page_renders(self):
        response = self.client.get(reverse("core:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Good things find their next chapter.")

    def test_signup_creates_user_and_redirects_to_login(self):
        response = self.client.post(reverse("core:signup"), {
            "username": "newmember",
            "email": "member@example.com",
            "password1": "Sufficiently-long-password-123",
            "password2": "Sufficiently-long-password-123",
        })
        self.assertRedirects(response, reverse("core:login"))
        self.assertTrue(User.objects.filter(username="newmember").exists())

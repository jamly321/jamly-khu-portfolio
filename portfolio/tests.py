from django.test import Client, TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse("portfolio:home")

    def test_home_page_renders_with_required_content(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jamly Khu")
        self.assertContains(response, "09317824980")
        self.assertContains(response, "jamlykhu417@gmail.com")
        self.assertContains(response, "Activities I Enjoy")
        self.assertContains(response, "My Life as a Student")
        for hobby in ["Basketball", "Badminton", "Hiking", "Watching Movies", "Listening to Music"]:
            self.assertContains(response, hobby)
        for tool in ["Figma", "Photoshop", "Video Editing", "Django", "JavaScript", "HTML", "CSS"]:
            self.assertContains(response, tool)

    def test_contact_form_valid_post_saves_message(self):
        payload = {
            "name": "Alex Rivera",
            "email": "alex@example.com",
            "subject": "Collaboration Inquiry",
            "message": "Hi Jamly, great portfolio! Would love to connect about a student project.",
        }
        response = self.client.post(self.url, data=payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)
        saved = ContactMessage.objects.first()
        self.assertEqual(saved.name, "Alex Rivera")
        self.assertEqual(saved.email, "alex@example.com")

    def test_contact_form_ajax_valid_and_invalid(self):
        invalid_resp = self.client.post(
            self.url,
            data={"name": "A", "email": "not-an-email", "subject": "Hi", "message": "short"},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(invalid_resp.status_code, 400)
        data = invalid_resp.json()
        self.assertFalse(data["success"])
        self.assertIn("email", data["errors"])
        self.assertEqual(ContactMessage.objects.count(), 0)

        valid_resp = self.client.post(
            self.url,
            data={
                "name": "Maria Santos",
                "email": "maria@example.com",
                "subject": "Hello Jamly",
                "message": "Really impressed by your student portfolio and clean design.",
            },
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(valid_resp.status_code, 200)
        self.assertTrue(valid_resp.json()["success"])
        self.assertEqual(ContactMessage.objects.count(), 1)

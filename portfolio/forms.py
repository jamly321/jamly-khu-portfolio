from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """Validated contact form with clean editorial styling hooks."""

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "placeholder": "Your full name",
                    "autocomplete": "name",
                    "class": "form-input",
                    "id": "id_name",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "placeholder": "you@example.com",
                    "autocomplete": "email",
                    "class": "form-input",
                    "id": "id_email",
                }
            ),
            "subject": forms.TextInput(
                attrs={
                    "placeholder": "What would you like to talk about?",
                    "class": "form-input",
                    "id": "id_subject",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "placeholder": "Write your message here...",
                    "rows": 5,
                    "class": "form-input form-textarea",
                    "id": "id_message",
                }
            ),
        }
        error_messages = {
            "name": {"required": "Please enter your name."},
            "email": {
                "required": "Please enter your email address.",
                "invalid": "Please enter a valid email address.",
            },
            "subject": {"required": "Please provide a brief subject."},
            "message": {"required": "Please write a message before sending."},
        }

    def clean_name(self):
        name = self.cleaned_data.get("name", "").strip()
        if len(name) < 2:
            raise forms.ValidationError("Please enter at least 2 characters for your name.")
        return name

    def clean_subject(self):
        subject = self.cleaned_data.get("subject", "").strip()
        if len(subject) < 3:
            raise forms.ValidationError("Please enter a subject of at least 3 characters.")
        return subject

    def clean_message(self):
        message = self.cleaned_data.get("message", "").strip()
        if len(message) < 10:
            raise forms.ValidationError("Please write a message of at least 10 characters.")
        return message

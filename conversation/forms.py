from django import forms

from .models import ConversationMessage

class ConversationMessageForm(forms.ModelForm):
    def clean_content(self):
        content = self.cleaned_data["content"].strip()
        if not content:
            raise forms.ValidationError("Write a message before sending it.")
        if len(content) > 5000:
            raise forms.ValidationError("Messages can be at most 5,000 characters.")
        return content

    class Meta:
        model = ConversationMessage
        fields = ("content",)
        widgets = {
            "content": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "maxlength": 5000,
                "placeholder": "Write a message…",
            })
        }

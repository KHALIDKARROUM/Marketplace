from django import forms
from django.core.exceptions import ValidationError

from .models import Item

INPUT_CLASSES = "form-control"
MAX_IMAGE_SIZE = 5 * 1024 * 1024


class ItemFormMixin:
    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image and image.size > MAX_IMAGE_SIZE:
            raise ValidationError("Images must be 5 MB or smaller.")
        return image


class NewItemForm(ItemFormMixin, forms.ModelForm):
    class Meta:
        model = Item
        fields = ("category", "name", "description", "price", "image")
        widgets = {
            "category": forms.Select(attrs={"class": INPUT_CLASSES}),
            "name": forms.TextInput(attrs={"class": INPUT_CLASSES, "placeholder": "What are you selling?"}),
            "description": forms.Textarea(attrs={"class": INPUT_CLASSES, "rows": 5, "placeholder": "Condition, details, collection options…"}),
            "price": forms.NumberInput(attrs={"class": INPUT_CLASSES, "min": "0", "step": "0.01", "placeholder": "0.00"}),
            "image": forms.ClearableFileInput(attrs={"class": INPUT_CLASSES, "accept": "image/png,image/jpeg,image/webp"}),
        }


class EditItemForm(ItemFormMixin, forms.ModelForm):
    class Meta:
        model = Item
        fields = ("name", "description", "price", "image", "is_sold")
        widgets = {
            "name": forms.TextInput(attrs={"class": INPUT_CLASSES}),
            "description": forms.Textarea(attrs={"class": INPUT_CLASSES, "rows": 5}),
            "price": forms.NumberInput(attrs={"class": INPUT_CLASSES, "min": "0", "step": "0.01"}),
            "image": forms.ClearableFileInput(attrs={"class": INPUT_CLASSES, "accept": "image/png,image/jpeg,image/webp"}),
            "is_sold": forms.CheckboxInput(attrs={"class": "form-check"}),
        }

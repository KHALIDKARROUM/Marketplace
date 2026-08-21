from django.shortcuts import redirect, render

from item.models import Category, Item
from .forms import SignupForm


def index(request):
    items = Item.objects.filter(is_sold=False).select_related("category", "create_by")[:6]
    return render(request, "core/index.html", {"categories": Category.objects.all(), "items": items})


def contact(request):
    return render(request, "core/contact.html")


def signup(request):
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("core:login")
    return render(request, "core/signup.html", {"form": form})

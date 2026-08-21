from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import EditItemForm, NewItemForm
from .models import Category, Item


def items(request):
    query = request.GET.get("query", "").strip()
    category_id = request.GET.get("category", "")
    selected_category = None
    listings = Item.objects.filter(is_sold=False).select_related("category", "create_by")
    if category_id:
        if not category_id.isdigit():
            return HttpResponseBadRequest("Invalid category filter.")
        selected_category = int(category_id)
        listings = listings.filter(category_id=selected_category)
    if query:
        listings = listings.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(request, "item/items.html", {
        "items": listings, "query": query, "categories": Category.objects.all(), "category_id": selected_category,
    })


def detail(request, pk):
    listing = get_object_or_404(Item.objects.select_related("category", "create_by"), pk=pk)
    related_items = Item.objects.filter(category=listing.category, is_sold=False).exclude(pk=listing.pk).select_related("create_by")[:3]
    return render(request, "item/detail.html", {"item": listing, "related_items": related_items})


@login_required
def edit(request, pk):
    listing = get_object_or_404(Item, pk=pk, create_by=request.user)
    form = EditItemForm(request.POST or None, request.FILES or None, instance=listing)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("item:detail", pk=listing.pk)
    return render(request, "item/form.html", {"form": form, "title": "Edit listing"})


@login_required
def new(request):
    form = NewItemForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        listing = form.save(commit=False)
        listing.create_by = request.user
        listing.save()
        return redirect("item:detail", pk=listing.pk)
    return render(request, "item/form.html", {"form": form, "title": "Create a listing"})


@login_required
@require_POST
def delete(request, pk):
    listing = get_object_or_404(Item, pk=pk, create_by=request.user)
    listing.delete()
    return redirect("dashboard:index")

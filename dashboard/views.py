from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from item.models import Item


@login_required
def index(request):
    items = Item.objects.filter(create_by=request.user).select_related("category")
    return render(request, "dashboard/index.html", {"items": items})

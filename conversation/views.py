from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from item.models import Item
from .forms import ConversationMessageForm
from .models import Conversation


@login_required
def new_conversation(request, item_pk):
    item = get_object_or_404(Item.objects.select_related("create_by"), pk=item_pk, is_sold=False)
    if item.create_by_id == request.user.id:
        return redirect("dashboard:index")

    conversation = Conversation.objects.filter(item=item, members=request.user).first()
    if conversation:
        return redirect("conversation:detail", pk=conversation.pk)

    form = ConversationMessageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            # Repeat the lookup so ordinary repeated submissions reuse one thread.
            conversation = Conversation.objects.filter(item=item, members=request.user).first()
            if conversation is None:
                conversation = Conversation.objects.create(item=item)
                conversation.members.add(request.user, item.create_by)
            message = form.save(commit=False)
            message.conversation = conversation
            message.create_by = request.user
            message.save()
        return redirect("conversation:detail", pk=conversation.pk)
    return render(request, "conversation/new.html", {"form": form, "item": item})


@login_required
def inbox(request):
    conversations = Conversation.objects.filter(members=request.user).select_related("item", "item__create_by").prefetch_related("members")
    return render(request, "conversation/inbox.html", {"conversations": conversations})


@login_required
def detail(request, pk):
    conversation = get_object_or_404(
        Conversation.objects.filter(members=request.user).select_related("item", "item__create_by").prefetch_related("message__create_by"),
        pk=pk,
    )
    form = ConversationMessageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        message = form.save(commit=False)
        message.conversation = conversation
        message.create_by = request.user
        message.save()
        return redirect("conversation:detail", pk=conversation.pk)
    return render(request, "conversation/detail.html", {"conversation": conversation, "form": form})

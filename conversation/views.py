from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

from item.models import Item
from .forms import ConversationMessageForm
from .models import Conversation  # Fixed capitalization

@login_required
def new_conversation(request, item_pk):
    item = get_object_or_404(Item, pk=item_pk)

    if item.create_by == request.user:
        return redirect('dashboard:index')

    # Fixed model reference and filter parameters
    conversations = Conversation.objects.filter(item=item).filter(members=request.user)

    if conversations.exists():
        return redirect('conversation:detail', pk=conversations.first().id)  # Fixed variable name

    if request.method == 'POST':
        form = ConversationMessageForm(request.POST)
        if form.is_valid():
            conversation = Conversation.objects.create(item=item)
            conversation.members.add(request.user)
            conversation.members.add(item.create_by)
            conversation.save()

            conversation_message = form.save(commit=False)
            conversation_message.conversation = conversation
            conversation_message.create_by = request.user
            conversation_message.save()

            return redirect('item:detail', pk=item_pk)
    else:
        form = ConversationMessageForm()

    return render(request, 'conversation/new.html', {'form': form})

@login_required
def inbox(request):
    # Fixed filter to use User instance instead of ID list
    conversations = Conversation.objects.filter(members=request.user)
    return render(request, 'conversation/inbox.html', {
        'conversations': conversations,
    })

@login_required
def detail(request, pk):
    # Fixed filter syntax and variable name
    conversation = Conversation.objects.filter(members=request.user).get(pk=pk)

    if request.method == 'POST':
        # Properly instantiate form with POST data
        form = ConversationMessageForm(request.POST)
        if form.is_valid():
            conversation_message = form.save(commit=False)
            conversation_message.conversation = conversation
            conversation_message.create_by = request.user
            conversation_message.save()
            return redirect('conversation:detail', pk=pk)
    else:
        # Proper empty form initialization
        form = ConversationMessageForm()

    return render(request, 'conversation/detail.html', {
        'conversation': conversation,
        'form': form,
    })
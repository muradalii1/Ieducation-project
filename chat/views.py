from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Message

@login_required
def chat_room(request):
    if request.method == "POST":
        content = request.POST.get("content")

        if content:
            Message.objects.create(
                user=request.user,
                content=content
            )

        return redirect("chat:room")

    messages = Message.objects.select_related("user").order_by("created_at")
    return render(request, "chat/chat.html", {"messages": messages})

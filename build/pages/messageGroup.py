from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from application.models import CIOExecutive, UserProfile, MessageGroup, Message, MessageReadStatus


def get_display_name(user):
    try:
        return user.cioexecutive.cio_name
    except CIOExecutive.DoesNotExist:
        return user.username


def messages_group(request, group_id):
    if not request.user.is_authenticated:
        return redirect("/login")

    user = request.user
    group = MessageGroup.objects.get(id=group_id)

    # Guard: user must be a member
    if not group.users.filter(id=user.id).exists():
        return HttpResponse("Forbidden", status=403)

    otherUsers = group.users.exclude(id=user.id)
    messages = group.messages.all()
    other_user_labels = [get_display_name(other_user) for other_user in otherUsers]
    message_data = [
        {
            "message": message,
            "sender_label": get_display_name(message.user),
        }
        for message in messages
    ]

    # Bulk mark messages as read
    unread_messages = messages.exclude(messagereadstatus__user=user).exclude(user=user)
    MessageReadStatus.objects.bulk_create(
        [MessageReadStatus(user=user, message=msg) for msg in unread_messages],
        ignore_conflicts=True
    )

    if request.method == "POST":
        newMessage = request.POST.get("requestMessage", "").strip()
        if newMessage:
            Message.objects.create(
                user=user,
                messageGroup=group,
                text=newMessage
            )
        return redirect("messageGroup", group_id=group.id)

    return render(request, "htmlFiles/messageGroup.html", {
        "group": group,
        "messages": messages,
        "messageData": message_data,
        "profile": user,
        "otherUsers": otherUsers,
        "otherUserLabels": other_user_labels,
    })

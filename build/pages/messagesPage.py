#messages page
from django.http import HttpResponse
from application.models import CIOExecutive, UserProfile, MessageGroup, MessageReadStatus
from django.shortcuts import render
from django.shortcuts import redirect
from build.functions.messageUser import get_or_create_group

from django.contrib.auth.models import User


def get_display_name(user):
    try:
        return user.cioexecutive.cio_name
    except CIOExecutive.DoesNotExist:
        return user.username

def messages_page(request):
    if not request.user.is_authenticated:
        return redirect("/login")

    user = request.user

    groups = user.messageGroups.all()
    users = User.objects.all()

    group_data = []

    for group in groups:
        unread_count = group.messages.exclude(
            messagereadstatus__user=user
        ).exclude(
            user=user
        ).count()

        otherUsers = group.users.exclude(id=user.id)
        other_user_labels = [get_display_name(other_user) for other_user in otherUsers]

        group_data.append({
            "group": group,
            "has_unread": unread_count > 0,
            "unread_count": unread_count,
            "otherUsers": otherUsers,
            "otherUserLabels": other_user_labels,
        })

    return render(request, "htmlFiles/messages.html", {
        "group_data": group_data,
        "users": users
    })

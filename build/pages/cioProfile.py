from django.http import HttpResponse
from application.models import UserProfile, CIOExecutive, CIOMembership
from django.shortcuts import render
from django.shortcuts import redirect
from application.models import UserProfile, CIOExecutive, CIOMembership, MessageGroup, Announcement
from django.db.models import Count
from django.contrib.auth.models import User

from django.contrib.auth.models import User

def get_or_create_message_group(current_profile, other_user_id):
    try:
        other_user = User.objects.get(id=int(other_user_id))
    except (User.DoesNotExist, ValueError):
        return None, "User not found"

    current_user = current_profile.user

    existing_groups = MessageGroup.objects.annotate(
        num_users=Count('users')
    ).filter(num_users=2, users=current_user).filter(users=other_user)

    if existing_groups.exists():
        return existing_groups.first(), None

    new_group = MessageGroup.objects.create()
    new_group.users.add(current_user, other_user)

    return new_group, None

def cio_profile(request, cio_id):

    profile = CIOExecutive.objects.get(id=cio_id)

    user = request.user
    userProfile = UserProfile.objects.get(user=user)

    
    

    if request.method == "POST":

        if request.POST.get("form_type") == "join_cio":
            membership, created = CIOMembership.objects.get_or_create(
                user=userProfile,
                cio=profile,
                defaults={"level": "member", "is_active": True}
            )
            if not created:
                # membership existed but was soft-deleted, reactivate it
                membership.is_active = True
                membership.save()

        if request.POST.get("form_type") == "leave_cio":
            CIOMembership.objects.filter(
                user=userProfile,
                cio=profile
            ).update(is_active=False)

        if request.POST.get("form_type") == "message_request":
            other_user_id = request.POST.get("other_user_id")
            group, error = get_or_create_message_group(userProfile, other_user_id)
            if error:
                return HttpResponse(error, status=400)
            return redirect("messageGroup", group_id=group.id)



    exists = CIOMembership.objects.filter(
            user=userProfile,
            cio=profile,
            is_active=True
    ).exists()

    announcements = Announcement.objects.filter(cio=profile)


    return render(request, "htmlFiles/cioProfile.html", {
        "profile": profile,
        "joinButton": exists,
        "announcements": announcements
    })
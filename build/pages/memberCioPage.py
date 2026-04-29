from django.shortcuts import redirect, render

from application.models import CIOMembership, UserProfile

def member_cios(request):
    if not request.user.is_authenticated:
        return redirect("login")

    user_profile, _ = UserProfile.objects.get_or_create(user=request.user)
    memberships = CIOMembership.objects.filter(
        user=user_profile,
        is_active=True
    ).select_related("cio")

    return render(
        request,
        "htmlFiles/memberCioPage.html",
        {"memberships": memberships},
    )

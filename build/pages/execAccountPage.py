#Alternative site for exec of CIO's to use
from django.shortcuts import redirect, render, get_object_or_404
from django.core.exceptions import PermissionDenied
from application.models import CIOExecutive, CIOMembership, Announcement

def exec_account_page(request, cio_id):
    if not request.user.is_authenticated:
        return redirect('exec_login')

    cio_profile = get_object_or_404(CIOExecutive, id=cio_id)

    is_owner = (cio_profile.user == request.user)
    is_membership_admin = CIOMembership.objects.filter(
        cio=cio_profile, 
        user__user=request.user, 
        level='admin'
    ).exists()

    if not (is_owner or is_membership_admin):
        return redirect('account')

    members = CIOMembership.objects.filter(
        cio=cio_profile,
        is_active=True,
    )

    if request.method == "POST":

        if request.FILES.get("image"):
            uploaded_file = request.FILES["image"]
            cio_profile.image = uploaded_file
            cio_profile.save()

        elif request.POST.get("cio_name"):
            new_name = request.POST.get("cio_name", "").strip()
            if new_name:
                cio_profile.cio_name = new_name
                cio_profile.save()

        elif request.POST.get("cio_description"):
            new_description = request.POST.get("cio_description", "").strip()
            if new_description:
                cio_profile.description = new_description
                cio_profile.save()

        elif request.POST.get("title"):
            title = request.POST.get("title", "").strip()
            body = request.POST.get("body", "").strip()
            if title and body:
                Announcement.objects.create(cio=cio_profile, title=title, body=body)


    announcements = Announcement.objects.filter(cio=cio_profile)

    return render(request, "htmlFiles/execAccount.html", {
        "profile": cio_profile,
        "members": members,
        "announcements": announcements
    })

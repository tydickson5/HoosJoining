from django.shortcuts import get_object_or_404, redirect, render

from application.models import CIOExecutive, CIOMembership


def cio_members(request, cio_id):
    if not request.user.is_authenticated:
        return redirect("exec_login")

    cio = get_object_or_404(CIOExecutive, id=cio_id)

    is_owner = cio.user == request.user
    is_membership_admin = CIOMembership.objects.filter(
        cio=cio,
        user__user=request.user,
        level="admin",
        is_active=True,
    ).exists()

    if not (is_owner or is_membership_admin):
        return redirect("account")

    memberships = CIOMembership.objects.filter(
        cio=cio,
        is_active=True,
    )

    context = {
        'cio': cio,
        'memberships': memberships
    }
    return render(request, 'htmlFiles/cioMembers.html', context)

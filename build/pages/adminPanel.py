from django.http import HttpResponse
from application.models import UserProfile, CIOExecutive, CIOMembership
from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect





def admin_panel(request, status):


    
    if(status != 1):
        return redirect("/login")



    cios = CIOExecutive.objects.all()

 
    if request.method == "POST":
        if request.method == "POST":
            if request.POST.get("form_type") == "swap_role":
                membership_id = request.POST.get("membership_id")
                print("POST data:", request.POST)
                print("membership_id from POST:", membership_id)
                print("all membership ids:", list(CIOMembership.objects.values_list("id", flat=True)))
                if membership_id:
                    membership = get_object_or_404(CIOMembership, id=membership_id)
                    membership.level = "member" if membership.level == "admin" else "admin"
                    membership.save()
                    return redirect(request.path)

            print("AFTER:", membership.level)
    memberships = CIOMembership.objects.select_related("user__user", "cio").filter(is_active=True)
    return render(request, "htmlFiles/adminPanel.html", {
        "cios": cios,
        "memberships": memberships,
    })

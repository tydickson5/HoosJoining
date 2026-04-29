from django.shortcuts import render, redirect
from application.models import UserAdministrators


def admin_login(request):

    if request.method == "POST":

        if request.POST.get("form_type") == "code_form":
            code = request.POST.get("code", "").strip()
            exists = UserAdministrators.objects.filter(code=code).exists()

            if exists:
                return redirect("adminPanel", status=1)
            else:
                print("not found")

    return render(request, "htmlFiles/adminLogin.html")
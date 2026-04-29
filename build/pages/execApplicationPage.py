#page where CIO execs can apply to receive special access
from django.shortcuts import render
from django.contrib.auth.models import User

from application.models import CIOExecutive


def exec_apply_page(request):

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        cio_name = request.POST.get('cio_name')

        # check if user email already exists
        if User.objects.filter(email=email).exists():
            return render(request, "htmlFiles/execApplication.html", {
                "error_message": "An account with this email already exists.",
            })

        # create Django User
        user = User.objects.create_user(username=email, email=email, password=password)

        # attach CIOExecutive profile to user
        CIOExecutive.objects.create(user=user, email=email, cio_name=cio_name)

        return render(request, "htmlFiles/execApplication.html", {
            "submitted": True,
        })

    return render(request, "htmlFiles/execApplication.html")

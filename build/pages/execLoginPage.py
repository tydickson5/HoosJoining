from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from application.models import CIOExecutive


def exec_login_page(request):

    # if user is already authenticated as an exec, send them to their account
    if request.user.is_authenticated and hasattr(request.user, 'cioexecutive'):
        return redirect('exec_account', cio_id=request.user.cioexecutive.id)

    error_message = ''
    #sends exec login form and handles login logic
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # basic validation to ensure email and password are provided
        if not email or not password:
            return render(request, "htmlFiles/execLogin.html", {
                "error_message": "Invalid password/email or not a CIO Executive.",
            })
        try:
            user = User.objects.get(email=email)
            authenticated_user = authenticate(request, username=user.username, password=password)

            if user is not None and hasattr(authenticated_user, 'cioexecutive'):
                login(request, authenticated_user)
                return redirect('exec_account', cio_id=authenticated_user.cioexecutive.id)
            else:
                error_message = 'Invalid credentials or not a CIO Executive.'

        except User.DoesNotExist:
            error_message = 'Invalid credentials or not a CIO Executive.'

    return render(request, "htmlFiles/execLogin.html", {
        "error_message": error_message,
    })
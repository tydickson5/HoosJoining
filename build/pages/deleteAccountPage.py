from django.shortcuts import redirect, render
from django.contrib.auth import logout


def delete_account_page(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == "POST":
        user = request.user
        logout(request)
        user.delete()
        return redirect('login')

    return render(request, "htmlFiles/deleteAccount.html")
from django.shortcuts import render

def login_page(request):
    return render(request, "htmlFiles/userLogin.html")
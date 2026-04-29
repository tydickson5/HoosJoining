#page for cios/search function

from django.http import HttpResponse
from application.models import UserProfile, CIOExecutive
from django.shortcuts import render

def home_page(request):


    try:
        profile = UserProfile.objects.get(user=request.user)
    finally:
        print('error')

    

    html = f"""
    <div>
        <a href='/account'>Account</a>
        <a href='/messages'>Messages</a>
        
    </div>
    <h1>Home</h1>
    <p>{profile}</p>
    """

    return render(request, "htmlFiles/home.html", {    
      "user": request.user,
      "profile": profile})
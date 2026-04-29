"""
URL configuration for build project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.shortcuts import redirect


from build.pages import memberCioPage, userAccountPage
from build.pages import userLoginPage
from build.pages import execLoginPage
from build.pages import execApplicationPage
from build.pages import execAccountPage
from build.pages import homePage
from build.pages import messagesPage
from build.pages import messageGroup
from build.pages import cioProfile
from build.pages import adminPanel
from build.pages import adminLogin
from build.pages import cioMemberPage
from build.pages import dashboard
from build.pages import deleteAccountPage


#home to redirect to account page
def home(request):
    return redirect('account')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('', home),
    path('login/', userLoginPage.login_page, name='login'),
    path('account/', userAccountPage.account_page, name='account'),
    path('exec/login/', execLoginPage.exec_login_page, name='exec_login'),
    path('exec/apply/', execApplicationPage.exec_apply_page, name='exec_apply'),
    path('exec/account/<int:cio_id>/', execAccountPage.exec_account_page, name='exec_account'),    
    path('home/', dashboard.dashboard, name='dashboard'),
    path('messages/', messagesPage.messages_page, name='messages'),
    path('messageGroup/<int:group_id>/', messageGroup.messages_group, name='messageGroup'),
    path("", include("uploads.urls")),
    path('cioProfile/<int:cio_id>/', cioProfile.cio_profile, name='cioProfile'),
    path('adminPanel/<int:status>/', adminPanel.admin_panel, name='adminPanel'),
    path('adminLogin/', adminLogin.admin_login, name='admin_login'),
    path('my-cios/', memberCioPage.member_cios, name='member_cios'),
    path('member_cios/<int:cio_id>/', cioMemberPage.cio_members, name='cio_members'),
    path("dashboard/", dashboard.dashboard, name = 'dashboard'),
    path("account/delete/", deleteAccountPage.delete_account_page, name="delete_account"),
]
    
    

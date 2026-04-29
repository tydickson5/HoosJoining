#profile is the object from the db
#user is the object from the auth which is stored in profile

from django.shortcuts import redirect, render

from application.models import UserProfile, CIOExecutive


def account_page(request):

    #if user is not authenticated make them log in
    if not request.user.is_authenticated:
        return redirect('login')
    
    is_executive = hasattr(request.user, 'cioexecutive')
    
    if is_executive:
        return redirect('exec_account', cio_id=request.user.cioexecutive.id)

    
    user = request.user


    #get or create a new profile for user
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    # to update profile image
    if request.method == "POST":
        if request.FILES.get("image"):
            profile.image = request.FILES["image"]
            profile.save()

    #get all users cios they are admins in
    admin_cios = CIOExecutive.objects.filter(
        ciomembership__user__user=user,
        ciomembership__level='admin')
    
    if request.method == "POST":
        if request.FILES.get("image"):
            uploaded_file = request.FILES["image"]
            profile.image = uploaded_file
            profile.save()


    return render(request, "htmlFiles/userAccount.html", {
        "profile": profile,
        "admin_cios": admin_cios,
    })
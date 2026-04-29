from django.shortcuts import render
from .models import TestUpload

def upload_file(request):
    if request.method == "POST":
        file = request.FILES.get("file")
        image = request.FILES.get("image")

        TestUpload.objects.create(
            file=file,
            image=image
        )
        uploads = TestUpload.objects.all()                 
        return render(request, "htmlFiles/upload.html",
            {"uploads": uploads})

    uploads = TestUpload.objects.all()                 
    return render(request, "htmlFiles/upload.html",
            {"uploads": uploads})
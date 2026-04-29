from django.shortcuts import render

# Create your views here.
def member_cios(request, cio_id):
    return render(request, "htmlFiles/cioMembers.html", )
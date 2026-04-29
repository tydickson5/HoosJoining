from django.shortcuts import render
from application.models import CIOExecutive


def dashboard(request):
    cios = CIOExecutive.objects.all()
    query = request.GET.get("q", "").strip()
    if query:
        cios_name = CIOExecutive.objects.filter(cio_name__icontains=query)
        cios_desc = CIOExecutive.objects.filter(description__icontains=query)
        cios = (cios_name | cios_desc).distinct()

    return render(request, "htmlFiles/dashboard.html", {
        "cios": cios,
        "query": query,
        "active": "dashboard",
    })

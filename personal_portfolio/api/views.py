from django.http import JsonResponse
from django.shortcuts import render
from .models import Project


def home(request):
    return render(request, "index.html")


def projects_api(request):
    projects = Project.objects.all().values(
        "title", "description", "technology_used", "image_url"
    )
    return JsonResponse(list(projects), safe=False)

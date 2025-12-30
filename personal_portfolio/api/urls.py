from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("api/projects/", projects_api, name="projects_api"),
]

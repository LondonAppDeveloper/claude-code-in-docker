"""
URL configuration for the config project.

https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""

from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("Hello from Django 6.1 running in Docker!")


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]

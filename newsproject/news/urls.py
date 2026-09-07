from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("bookmark/", views.bookmark),
    path("<str:category>/", views.category),
    ]
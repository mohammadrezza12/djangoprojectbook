from django.urls import path
from .views import hompagesheet

urlpatterns = [
    path("", hompagesheet, name="home"),
]
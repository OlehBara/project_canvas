# maze_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.maze_view, name='maze'),
]
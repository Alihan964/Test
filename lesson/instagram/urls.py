
from django.urls import path
from . import views

urlpatterns = [
    path('home', views.home, name='home'),
    path('books', views.home, name='books'),
    path('index', views.home_html, name='index')
]


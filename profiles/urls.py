from django.urls import path
from .views import *

urlpatterns = [
    path('', Home, name='home'),
    path('profile/', Upload_Profile, name='profile'),
    path('search/', Search_Profile, name='search'),
    path('delete/', Delete_Profile, name='delete'),
]
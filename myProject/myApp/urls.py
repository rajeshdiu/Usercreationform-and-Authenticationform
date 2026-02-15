
from django.contrib import admin
from django.urls import path,include
from myApp.views import *

urlpatterns = [
   path('registerPage/',registerPage,name="registerPage"),
   path('loginPage/',loginPage,name="loginPage"),
   path('logout/', logoutUser, name='logout'),
   path('homePage/', homePage, name='homePage'),
]

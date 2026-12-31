from django.urls import path
from core.views import home,lgin
urlpatterns = [
    path('lg/',lgin,name='login' ),
    path('',home,name='home')
   
]

from django.urls import path 
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('api', views.showApiTest, name='showAPI'),
    path('network', views.showNetworkTest, name='showNetwork'),
    path('some', views.showSomeApiTest, name='someAPI'),
]

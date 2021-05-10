from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.showProcessTest, name='process'),
    re_path(r'^action/(\d+)/$', views.showVideo, name='action'),
    re_path(r'^silence/(\d+)/$', views.showPic, name='silence'),
]

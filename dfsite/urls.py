from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('NN_index.urls')),
    path('process/', include('process.urls')),
]
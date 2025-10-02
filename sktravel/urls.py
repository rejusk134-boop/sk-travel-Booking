
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('grappelli/', admin.site.urls),
    path('admin/', admin.site.urls),
]

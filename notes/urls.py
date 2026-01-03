from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect("notes/")),
    path('notes/', include("base.urls")),
    path('users/', include("users.urls")),
]

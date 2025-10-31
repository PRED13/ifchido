# interprete_web/urls.py

from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')), # Enlaza a las rutas de tu app 'core'
]

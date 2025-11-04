from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Añadimos la ruta vacía ('') para que cargue las URLs de estudiantes
    path('', include('estudiantes.urls')), 
]
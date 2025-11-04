from django.urls import path
from . import views

urlpatterns = [
    # Mapea la ruta raíz de la app ('/') a la vista del formulario
    path('', views.registro_estudiante, name='registro_estudiante'),
    
    # La ruta para la página de éxito sigue igual
    path('exito/', views.registro_exitoso, name='exito_registro'),
]
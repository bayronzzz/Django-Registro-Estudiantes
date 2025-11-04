from django import forms
from .models import Estudiante
import re

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'correo']
        # El campo 'correo' se valida automáticamente como EmailField [cite: 17]
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    # --- Validación Personalizada del Nombre (Método clean_nombre) ---
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        # Expresión regular para buscar dígitos (números) en el nombre
        if re.search(r'\d', nombre):
            # El nombre no puede contener números [cite: 15]
            raise forms.ValidationError(
                "El nombre no puede contener números. Por favor, ingrese solo letras."
            )
        return nombre

    # --- Validación Personalizada de la Edad (Método clean_edad) ---
    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        # La edad debe ser mayor o igual a 5 años [cite: 16]
        if edad is not None and edad < 5:
            raise forms.ValidationError(
                "La edad mínima de registro debe ser de 5 años."
            )
        return edad
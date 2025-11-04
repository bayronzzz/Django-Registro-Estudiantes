from django.shortcuts import render, redirect
from .forms import EstudianteForm

def registro_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            # Guardar el nuevo estudiante en la base de datos
            form.save()
            # Redirigir a una página de éxito si los datos son válidos [cite: 28]
            return redirect('exito_registro')
    else:
        # Mostrar el formulario si es una solicitud GET [cite: 25]
        form = EstudianteForm()

    # Renderiza 'formulario.html' [cite: 31]
    return render(request, 'estudiantes/formulario.html', {'form': form})

def registro_exitoso(request):
    # Renderiza 'exito.html' [cite: 32]
    return render(request, 'estudiantes/exito.html')
from django.shortcuts import render

from django.shortcuts import render

def listado_platos(request):
    platos = [
        {'nombre': 'Lomo Saltado', 'categoria': 'Fondo', 'precio': 32.00},
        {'nombre': 'Ceviche Clásico', 'categoria': 'Entrada', 'precio': 28.50},
        {'nombre': 'Causa Limeña', 'categoria': 'Entrada', 'precio': 16.00},
        {'nombre': 'Arroz con Pollo', 'categoria': 'Fondo', 'precio': 19.50},
        {'nombre': 'Arroz con Mariscos', 'categoria': 'Fondo', 'precio': 35.00},
        {'nombre': 'Suspiro a la Limeña', 'categoria': 'Postre', 'precio': 14.00},
    ]
    return render(request, 'gestion/platos.html', {'platos': platos})
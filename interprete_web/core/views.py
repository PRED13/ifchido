# core/views.py

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .interpreter import ejecutar_codigo 
import json

def index(request):
    """Maneja la solicitud GET para mostrar la página principal."""
    return render(request, 'index.html')

@csrf_exempt 
def ejecutar(request):
    """Maneja la solicitud POST para ejecutar el código y retornar la traza."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            codigo = data.get('codigo', '')
            
            resultado = ejecutar_codigo(codigo)
            
            return JsonResponse(resultado)
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Formato JSON inválido."}, status=400)
    
    return JsonResponse({"success": False, "error": "Método no permitido."}, status=405)
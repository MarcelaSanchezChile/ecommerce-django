from django.shortcuts import render
from .models import Producto
# Create your views here.


def catalogo(request):
    productos = Producto.objects.filter(activo=True)
    return render(request, 'productos/catalogo.html', {'productos': productos})
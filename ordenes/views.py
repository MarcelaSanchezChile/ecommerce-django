from django.shortcuts import render, redirect

# Create your views here.
from django.contrib.auth.decorators import login_required
from .models import Orden, ItemOrden
from productos.models import Producto

@login_required
def confirmar_compra(request):
    carrito = request.session.get('carrito', {})

    if not carrito:
        return redirect('catalogo')

    orden = Orden.objects.create(usuario=request.user)

    for producto_id, cantidad in carrito.items():
        producto = Producto.objects.get(id=producto_id)
        subtotal = producto.precio * cantidad

        ItemOrden.objects.create(
            orden=orden,
            producto=producto,
            cantidad=cantidad,
            subtotal=subtotal
        )

    request.session['carrito'] = {}
    return redirect('catalogo')
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm

def listar_disponibles(request):
    productos = Producto.objects.filter(estado='disponible')
    return render(request, 'listar_productos.html', {'productos': productos, 'titulo': 'Ropa disponible'})

def listar_vendidas(request):
    productos = Producto.objects.filter(estado='vendida')
    return render(request, 'listar_productos.html', {'productos': productos, 'titulo': 'Ropa ya comprada'})

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'detalle_producto.html', {'producto': producto})

def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_artista:disponibles')
    else:
        form = ProductoForm()
    return render(request, 'formulario_producto.html', {'form': form})

def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('app_artista:disponibles')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'formulario_producto.html', {'form': form})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('app_artista:disponibles')
    return render(request, 'confirmar_borrar.html', {'producto': producto})
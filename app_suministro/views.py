# app_suministro/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Proveedor, Producto
from .forms import ProveedorForm, ProductoForm

# VISTAS PARA PROVEEDOR (CRUD Básico)

def listar_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'suministro/listar_proveedores.html', {'proveedores': proveedores})

def detalle_proveedor(request, provedor_id):
    proveedor = get_object_or_404(Proveedor, pk=provedor_id)
    productos = proveedor.productos.all()
    return render(request, 'suministro/detalle_proveedor.html', {'proveedor': proveedor, 'productos': productos})

def crear_proveedor(request):
    if request.method == 'POST':
        form = ProveedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('app_suministro:listar_proveedores'))
    else:
        form = ProveedorForm()
    
    return render(request, 'suministro/formulario.html', {'form': form, 'titulo': 'Registrar Nuevo Proveedor'})

# VISTAS PARA PRODUCTO (CREATE)

def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES) 
        if form.is_valid():
            producto = form.save()
            return redirect('app_suministro:detalle_proveedor', provedor_id=producto.proveedor.pk)
    else:
        form = ProductoForm()
        
    return render(request, 'suministro/formulario.html', {'form': form, 'titulo': 'Registrar Nuevo Producto'})


# VISTAS PARA BORRADO

def confirmar_borrado_proveedor(request, provedor_id):
    proveedor = get_object_or_404(Proveedor, pk=provedor_id)
    return render(request, 'suministro/confirmar_borrar.html', {'proveedor': proveedor})

def borrar_proveedor(request, provedor_id):
    proveedor = get_object_or_404(Proveedor, pk=provedor_id)
    if request.method == 'POST':
        proveedor.delete()
    return redirect(reverse('app_suministro:listar_proveedores'))
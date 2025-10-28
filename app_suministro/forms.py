# app_suministro/forms.py

from django import forms
from .models import Proveedor, Producto

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = '__all__'

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        # Incluye todos los nuevos campos: descripcion, stock, marca, precio_unitario, imagen_producto
        # Excluye 'id_producto' y 'fecha_creacion' ya que son automáticos
        exclude = ('id_producto', 'fecha_creacion',)
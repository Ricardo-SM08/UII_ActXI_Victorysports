# app_suministro/models.py

from django.db import models

class Proveedor(models.Model):
    id_proveedor = models.AutoField(primary_key=True)
    nombre_empresa = models.CharField(max_length=150, unique=True, default='Empresa Desconocida')
    telefono_empresa = models.CharField(max_length=15, default='0000000000')
    email_empresa = models.EmailField(max_length=100, default='contacto@ejemplo.com')
    
    def __str__(self):
        return self.nombre_empresa

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"

class Producto(models.Model):
    id_producto = models.AutoField(primary_key=True)
    
    # CLAVE FORÁNEA: Proveedor
    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.CASCADE,
        related_name='productos', 
        verbose_name='Proveedor'
    )
    
    # 🟢 CAMPOS AÑADIDOS
    nombre = models.CharField(max_length=100, default='Producto')
    descripcion = models.TextField(default='Descripción pendiente.') # 🟢 Campo Faltante
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0.00) # Renombrado
    stock = models.IntegerField(default=0)
    marca = models.CharField(max_length=100, default='Sin Marca') # Campo Faltante
    
    # Usaremos ImageField, que requiere Pillow y la configuración de MEDIA
    imagen_producto = models.ImageField(
        upload_to='img_productos/',
        blank=True,
        null=True,
        verbose_name='Imagen del Producto'
    )
    
    fecha_creacion = models.DateTimeField(auto_now_add=True) # 🟢 Campo Faltante (Se registra al crearse)


    def __str__(self):
        return f"{self.nombre} (Prov: {self.proveedor.nombre_empresa})"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
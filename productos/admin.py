from django.contrib import admin
from .models import Producto
# Register your models here.

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'creado_en', 'actualizado_en')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('creado_en', 'actualizado_en')

admin.site.register(Producto, ProductoAdmin)
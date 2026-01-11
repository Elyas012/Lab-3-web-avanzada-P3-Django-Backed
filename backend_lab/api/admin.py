from django.contrib import admin
from .models import Producto

# Register your models here.

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'creado')
    list_filter = ('creado',)
    search_fields = ('nombre', 'descripcion')

admin.site.register(Producto, ProductoAdmin)

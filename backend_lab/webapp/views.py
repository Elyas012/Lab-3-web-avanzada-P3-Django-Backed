from django.shortcuts import render, redirect, get_object_or_404
from api.models import Producto

def product_panel(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        precio = request.POST.get('precio')
        Producto.objects.create(nombre=nombre, descripcion=descripcion, precio=precio)
        return redirect('product_panel')

    productos = Producto.objects.all()
    return render(request, 'webapp/index.html', {'productos': productos})

def edit_product(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre')
        producto.descripcion = request.POST.get('descripcion')
        producto.precio = request.POST.get('precio')
        producto.save()
        return redirect('product_panel')
    return render(request, 'webapp/edit_product.html', {'producto': producto})

def delete_product(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
    return redirect('product_panel')

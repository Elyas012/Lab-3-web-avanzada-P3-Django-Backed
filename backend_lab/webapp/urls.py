from django.urls import path
from .views import product_panel, edit_product, delete_product

urlpatterns = [
    path('', product_panel, name='product_panel'),
    path('edit/<int:pk>/', edit_product, name='edit_product'),
    path('delete/<int:pk>/', delete_product, name='delete_product'),
]

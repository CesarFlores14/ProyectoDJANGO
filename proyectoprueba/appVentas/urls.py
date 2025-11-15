from django.contrib import admin
from django.urls import path, include
from appVentas import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('clientes/', views.listar_clientes, name='listar_clientes'),
    path('nuevo_cliente/', views.crear_cliente, name='nuevo_cliente'),
    path('eliminar_cliente/<int:id_cliente>/', views.eliminar_cliente, name='eliminar_cliente'),
    path('modificar_cliente/<int:id_cliente>/', views.modificar_cliente, name='modificar_cliente'),
    path('tiendas/', views.listar_tiendas, name='listar_tiendas'),
    path('nuevo_tienda/', views.crear_tienda, name='nuevo_tienda'),
    path('eliminar_tienda/<int:id_tienda>/', views.eliminar_tienda, name='eliminar_tienda'),
    path('modificar_tienda/<int:id_tienda>/', views.modificar_tienda, name='modificar_tienda'),
]
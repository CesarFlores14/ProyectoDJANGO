from django.shortcuts import render, redirect, get_object_or_404
from .forms import clienteForm, tiendaForm, comprasForm
from .models import Cliente, Tienda

# Create your views here.
def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {'clientes': clientes})

def crear_cliente(request):
    if request.method == 'POST':
        form = clienteForm(request.POST)
        if form.is_valid():
            Cliente.objects.create(
                nombre=form.cleaned_data['nombre'],
                email=form.cleaned_data['email']
            )
            return redirect('listar_clientes')
    else:
        form = clienteForm()
        return render(request, 'nuevo_cliente.html', {'form': form})
    
def eliminar_cliente(request, id_cliente):
    cliente = get_object_or_404(Cliente, pk=id_cliente)
    cliente.delete()
    return redirect('listar_clientes')

def modificar_cliente(request, id_cliente):
    cliente = get_object_or_404(Cliente, pk=id_cliente)
    if request.method == 'POST':
        form = clienteForm(request.POST)
        if form.is_valid():
            cliente.nombre = form.cleaned_data['nombre']
            cliente.email = form.cleaned_data['email']
            cliente.save()
            return redirect('listar_clientes')
    else:
        form = clienteForm(initial={'nombre': cliente.nombre, 'email': cliente.email})
    return render(request, 'modificar_cliente.html', {'form': form, 'id_cliente': id_cliente})

def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return render(request, 'listar_tiendas.html', {'tiendas': tiendas})

def crear_tienda(request):
    if request.method == 'POST':
        form = tiendaForm(request.POST)
        if form.is_valid():
            Tienda.objects.create(
                nombre=form.cleaned_data['nombre'],
                direccion=form.cleaned_data['direccion']
            )
            return redirect('listar_tiendas')
    else:
        form = tiendaForm()
        return render(request, 'nuevo_tienda.html', {'form': form})

def eliminar_tienda(request, id_tienda):
    tienda = get_object_or_404(Tienda, pk=id_tienda)
    tienda.delete()
    return redirect('listar_tiendas')

def modificar_tienda(request, id_tienda):
    tienda = get_object_or_404(Tienda, pk=id_tienda)
    if request.method == 'POST':
        form = tiendaForm(request.POST)
        if form.is_valid():
            tienda.nombre = form.cleaned_data['nombre']
            tienda.direccion = form.cleaned_data['direccion']
            tienda.save()
            return redirect('listar_tiendas')
    else:
        form = tiendaForm(initial={'nombre': tienda.nombre, 'direccion': tienda.direccion})
    return render(request, 'modificar_tienda.html', {'form': form, 'id_tienda': id_tienda})
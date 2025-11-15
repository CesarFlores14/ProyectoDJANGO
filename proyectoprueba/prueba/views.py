from django.shortcuts import render, HttpResponse, redirect
from django.urls import reverse
from datetime import datetime
from .forms import ClienteForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages

# Create your views here.
def home(request):
    """Vista para la página inicial"""
    return render(request, 'home.html')

def saludo(request):
    return HttpResponse("Hola mundo desde Django")
def infousuario(request):
    nombre="Alan Brito"
    edad=25
    return HttpResponse(f"Hola soy {nombre} mi edad es {edad}")

def saludo_mejorado(request, nombre, edad):
    return HttpResponse(f"Hola soy {nombre} mi edad es {edad}")

def tabla_multiplicar(request, numero):
    resultado=""
    for i in range(1,11):
        resultado+=f"{numero} x {i} = {numero*i} <br>"
    return HttpResponse(resultado)

def saludo2(request):
    datos = {
        'nombre': 'Alan Brito',
        'edad': 25
    }
    return render(request, 'saludo.html', datos)

def info(request):
    return render(request, 'informacion.html')

def nuevo_saludo(request, nombre, edad):
    datos = {
        'nombre': nombre,
        'edad': edad
    }
    return render(request, 'saludo.html', datos)

def tabla_producto(request, numero):
    resultados = []
    for i in range(1, 11):
        resultados.append(f"<tr><td>{numero} x </td> <td>{i} = </td> <td>{numero * i}</td></tr>")
    contexto = {
        'numero': numero,
        'resultados': resultados
    }
    return render(request, 'tabla.html', contexto)

def formulario_cliente(request):
    datos = None
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        anio_nacimiento = request.POST.get('anio_nacimiento')
        pais = request.POST.get('pais')
        edad = datetime.now().year - int(anio_nacimiento)
        datos = {
            'nombre': nombre,
            'email': email,
            'edad': edad,
            'anio_nacimiento': anio_nacimiento,
            'pais': pais
        }
    return render(request, 'formulario.html', {'datos': datos})


def crear_cliente(request):
    datos = None
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        datos = form.cleaned_data 
        return render (request, 'cliente_exito.html',{'datos':datos})
    else:
        inicial ={
            'nombre':'',
            'email':'',
            'anio_nacimiento':'',
            'pais':'',
        }
        form = ClienteForm(initial=inicial)
    return render(request, 'crear_cliente.html', {'form': form}, {'datos': datos})

def registro_equipo(request):
    # Diccionario con 5 nombres de estudiantes que se mostrarán en el formulario
    estudiantes = {
        'nom1': 'Estudiante A',
        'nom2': 'Estudiante B',
        'nom3': 'Estudiante C',
        'nom4': 'Estudiante D',
        'nom5': 'Estudiante E',
    }

    datos = None
    if request.method == 'POST':
        nombre = request.POST.get('nombre_equipo')
        # permitir que los nombres de integrantes se sobrescriban desde el formulario
        nom1 = request.POST.get('nom1') or estudiantes['nom1']
        nom2 = request.POST.get('nom2') or estudiantes['nom2']
        nom3 = request.POST.get('nom3') or estudiantes['nom3']
        nom4 = request.POST.get('nom4') or estudiantes['nom4']
        nom5 = request.POST.get('nom5') or estudiantes['nom5']
        # jefe será seleccionado entre los nombres de 'estudiantes' (o enviado directamente)
        jefe = request.POST.get('jefe') or nom1
        membresia = request.POST.get('membresia')
        precio = request.POST.get('precio')
        cantidad = request.POST.get('cantidad')
        datos = {
            'nombre_equipo': nombre,
            'nom1': nom1,
            'nom2': nom2,
            'nom3': nom3,
            'nom4': nom4,
            'nom5': nom5,
            'jefe': jefe,
            'membresia': membresia,
            'precio': precio,
            'cantidad': cantidad
        }

    context = {
        'datos': datos,
        'estudiantes': estudiantes,
    }
    return render(request, 'registro.html', context)


# ============ VISTAS DE AUTENTICACIÓN ============

def login_view(request):
    """Vista de login para usuarios de prueba"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Usuario o contraseña inválidos.')
    
    return render(request, 'login.html')


def logout_view(request):
    """Vista de logout"""
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente.')
    return redirect('home')


@login_required(login_url='login')
def dashboard(request):
    """Dashboard protegido - solo usuarios autenticados"""
    user = request.user
    context = {
        'username': user.username,
        'is_crud_user': user.has_perm('prueba.add_something') or user.groups.filter(name='CRUD').exists(),
    }
    return render(request, 'dashboard.html', context)
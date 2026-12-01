from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Alumno, Grupo

@login_required
def lista_alumnos(request):
    alumnos = Alumno.objects.all()
    return render(request, 'alumnos/lista_alumnos.html', {'alumnos': alumnos})

@login_required
def detalle_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    return render(request, 'alumnos/detalle.html', {'alumno': alumno})

def registrar_alumno(request):
    if request.method == 'POST':
        matricula = request.POST.get('matricula')
        nombre = request.POST.get('nombre')
        apellidos = request.POST.get('apellidos')
        fecha_nacimiento = request.POST.get('fecha_nacimiento')
        grupo_id = request.POST.get('grupo_id')

        Alumno.objects.create(
            matricula=matricula,
            nombre=nombre,
            apellidos=apellidos,
            fecha_nacimiento=fecha_nacimiento,
            grupo_id=grupo_id
        )
        return redirect('lista_alumnos')
    
    grupos = Grupo.objects.all()
    return render(request, 'alumnos/registrar_alumno.html', {'grupos': grupos})

    from django.contrib.auth.forms import UserCreationForm

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        def UserCreationForm():
            ...

        form = UserCreationForm()
    return render(request, 'alumnos/registro.html', {'form': form})



from django.contrib import messages
from .forms import AlumnoForm

@login_required
def nuevo_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno registrado')
            return redirect('lista_alumnos')
    else:
        form = AlumnoForm()
    
    return render(request, 'alumnos/form.html', {'form': form})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Alumno
from .forms import AlumnoForm


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('lista_alumnos')
        else:
            return render(request, 'alumnos/login.html', {'error': 'Usuario o contraseña incorrectos'})
    return render(request, 'alumnos/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return redirect('login')


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'alumnos/registro.html', {'form': form})


@login_required
def lista_alumnos(request):
    alumnos = Alumno.objects.all()
    return render(request, 'alumnos/lista_alumnos.html', {'alumnos': alumnos})


@login_required
def detalle_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    return render(request, 'alumnos/detalle.html', {'alumno': alumno})


@login_required
def registrar_alumno(request):
   
    return redirect('nuevo_alumno')


@login_required
def nuevo_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno registrado')
            return redirect('lista_alumnos')
    else:
        form = AlumnoForm()

    return render(request, 'alumnos/form.html', {'form': form})
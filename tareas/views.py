from django.shortcuts import render, redirect
from .forms import TareaForm
from django.contrib.auth import login, logout, authenticate, get_user
from django.contrib.auth.decorators import login_required

TAREAS = [
    {'titulo': 'Tarea 1', 'descripcion': 'Descripción de la tarea 1','usuario':None},
    {'titulo': 'Tarea 2', 'descripcion': 'Descripción de la tarea 2','usuario':None},
    {'titulo': 'Tarea 3', 'descripcion': 'Descripción de la tarea 3','usuario':None},
]

def home(request):
    return render(request, 'home.html')

@login_required
def lista_tareas(request):
    tareas = [tarea for tarea in TAREAS if tarea['usuario'] == get_user(request)]
    return render(request, 'lista_tareas.html', {'tareas': tareas})

@login_required
def detalle_tarea(request, titulo):
    try:
        tarea = [t for t in TAREAS if t['titulo'] == titulo][0]
        if tarea['usuario'] == get_user(request):
            return render(request, 'detalle_tarea.html', {'tarea': tarea})
        else:
            return render(request, 'detalle_tarea.html', { 'error': 'No tiene permisos para ver el detalle de la tarea.'})
    except IndexError:
        return render(request, 'detalle_tarea.html', { 'error': 'La tarea no existe.'})

@login_required
def agregar_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            titulo = form.cleaned_data['titulo']
            descripcion = form.cleaned_data['descripcion']
            usuario = get_user(request)
            TAREAS.append({'titulo': titulo, 'descripcion': descripcion, 'usuario': usuario})
            return redirect(lista_tareas)
    else:
        form = TareaForm()
    return render(request, 'agregar_tarea.html', {'form':form})

@login_required    
def eliminar_tarea(request, titulo):
    global TAREAS
    TAREAS = [tarea for tarea in TAREAS if not (tarea['titulo'] == titulo and tarea['usuario'] == get_user(request))]
    return redirect(lista_tareas)

def login_view(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(lista_tareas)
        return render(request, 'login.html', {'error_message': 'Invalid username or password.'})
    else:
        return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect(lista_tareas)
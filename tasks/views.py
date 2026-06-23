from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User # Regsitrar usuarios
from django.contrib.auth import login, logout, authenticate
from django.db import IntegrityError # Para manejar errores de integridad, como cuando se intenta registrar un usuario con un nombre de usuario que ya existe
from .forms import TaskForm
from .models import Task # Se importa el modelo de las tareas
from django.utils import timezone # No es el mismo método timezone nativo de Python, este pertenece a django.utils
from django.contrib.auth.decorators import login_required # Decorador para proteger funciones

# Create your views here.

def home(request): # request es un parámetro que django le oferece para obtener info del cliente que visita la página
    return render(request, 'home.html')

def signup(request):
    if request.method == 'GET':
        return render(request, 'signup.html', {
        'form' : UserCreationForm
    })
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                # Register user
                user = User.objects.create_user(username=request.POST['username'], password=request.POST['password1']) # Se crea un usuario que puede ser guardado en la DB
                user.save() # Se guarda en la DB
                login(request, user) # Se logea al usuario 
                return redirect('tasks') # Redirige a la página de tareas
            except IntegrityError:
                return render(request, 'signup.html', {
                'form' : UserCreationForm,
                'error' : 'Username already exists'
            })
        return render(request, 'signup.html', {
        'form' : UserCreationForm,
        'error' : 'Passwords do not match'
        })

@login_required # Se necesita hacer login con un usuario para acceder a esta vista
def tasks(request):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=True) # Se filtra para que solo muestre las tareas del usuario actual. Si la fecha de completado (que en el modelo se llama datecompleted) es nula (se evalua con __isnull) se debe mostrar, para ver solo las tareas pendientes
    
    return render(request, 'tasks.html', {
        'tasks' : tasks
    })

@login_required
def tasks_completed(request):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=False).order_by('-datecompleted') # Se ordena de la última hasta la anterior fecha de completado
    return render(request, 'tasks.html', {
        'tasks' : tasks
    })

@login_required
def create_task(request):
    if request.method == 'GET':
        return render(request, 'create_task.html', {
            'form' : TaskForm
        })
    else: # Si es POST
        try:
            form = TaskForm(request.POST)
            new_task = form.save(commit=False) # commit=False para no guardar el formulario en la DB, sino para obtener una instancia del modelo sin guardarla aún
            new_task.user = request.user # Asignar el usuario actual a la tarea
            new_task.save() # Guardar la tarea en la DB
            print(new_task)
            return redirect('tasks')
        except ValueError:
            return render(request, 'create_task.html', {
                'form' : TaskForm,
                'error' : 'Please provide valid data'
            })

@login_required
def task_detail(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, pk=task_id, user=request.user) # Se busca la tarea donde la primary key sea igual al ID que se le pasa a la función, sino no la encuentra muestra error 404, pero no se cae el servidor. Los parámetros que se le dan a la función son: el modelo de BD, la pk que coincida con la de la URL, y el usuario que está logeado (para que solo vea sus tareas)
        form = TaskForm(instance=task) # La propiedad instance recibe una tarea, y llena el formulario con dicha tarea
        return render(request, 'task_detail.html', {'task' : task, 'form' : form})
    else:
        try:
            task = get_object_or_404(Task, pk=task_id, user=request.user)
            form = TaskForm(request.POST, instance=task)
            form.save()
            return redirect('tasks')
        except ValueError:
            return render(request, 'task_detail.html', {'task' : task, 'form' : form, 'error' : 'Error updating task'})

@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecompleted = timezone.now()
        task.save()
        return redirect('tasks')

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('tasks')

@login_required
def signout(request):
    logout(request)
    return redirect('home')

def signin(request):
    if request.method == 'GET':
        return render(request, 'signin.html', {
            'form' : AuthenticationForm,
        })
    else:
        user = authenticate(
            request, username=request.POST['username'], password=request.POST['password'])
        
        # Si el usuario está vacío
        if user is None:
            return render(request, 'signin.html', {
            'form' : AuthenticationForm,
            'error' : 'Username or password is incorrect'
        })
        else:
            login(request, user)
            return redirect('tasks')

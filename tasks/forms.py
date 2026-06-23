from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta: # La clase meta es una clase interna que se utiliza para configurar el formulario
        model = Task # El modelo que se va a utilizar para crear el formulario
        fields = ['title', 'description', 'important'] # Los campos que se van a mostrar en el formulario, en este caso el título, la descripción y si es importante o no
        widgets = { # Este diccionario sirve para especificar otros atributos de los inputs ('title', 'description', 'important') que se están generando
            'title' : forms.TextInput(attrs={ 'class' : 'form-control', 'placeholder' : 'Write a title'}),
            'description' : forms.Textarea(attrs={ 'class' : 'form-control', 'placeholder' : 'Write a description'}),
            'important' : forms.CheckboxInput(attrs={ 'class' : 'form-check-input m-auto'}),
        }
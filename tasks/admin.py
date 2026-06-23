from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    readonly_fields = ('created', ) # This will make the 'created' field read-only in the admin interface, so it cannot be edited after the task is created.
    # SE PONE COMA PORQUE ES UNA TUPLA DE UN SOLO ELEMENTO, SI NO SE PONE LA COMA, PYTHON NO LO RECONOCERÁ COMO UNA TUPLA Y NO FUNCIONARÁ CORRECTAMENTE.

# Register your models here.
admin.site.register(Task, TaskAdmin) # This line registers the Task model with the admin site, allowing you to manage tasks through the Django admin interface.
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True) # blank=True allows the field to be empty in forms, null=True allows the field to be null in the database
    created = models.DateTimeField(auto_now_add=True) # automatically set the field to now when the object is first created
    datecompleted = models.DateTimeField(null=True, blank=True) # allows the field to be null in the database, since a task may not be completed yet. blank=True significa opcional para el administrador
    important = models.BooleanField(default=False) # default value is False
    user = models.ForeignKey(User, on_delete=models.CASCADE) # when the user is deleted, all their tasks will be deleted as well
    
    def __str__(self):
        return self.title + ' - by ' + self.user.username # this will return the title of the task and the username of the user who created it when we print a Task object
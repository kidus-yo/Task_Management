from django.db import models
from django.conf import settings

class Category(models.Model):
  class Meta:
    constraints = [
      models.UniqueConstraint(
        fields=['user', 'name'],
        name= 'unique_category_per_user',
      )
    ]
  user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    related_name='categories',
  )
  name = models.CharField(max_length=100)
  description = models.TextField(blank=True)
  created_at = models.DateTimeField(auto_now_add=True)

class Task(models.Model):
 
 user = models.ForeignKey(
   settings.AUTH_USER_MODEL,
   on_delete=models.CASCADE,
   related_name='tasks'
 )
  
 category = models.ForeignKey(
    Category,
    on_delete=models.SET_NULL,
    related_name='categories',
    blank=True,
    null=True

 )
 class Priority(models.TextChoices):
    LOW = 'low', 'LOW',
    MEDIUM = 'medium', 'MEDIUM'
    HIGH= 'high', 'HIGH',
 class Status(models.TextChoices):
   TODO = 'todo', 'TODO',
   IN_PROGRESS = 'in_progress', 'IN_PROGRESS',
   COMPLETED = 'completed', 'COMPLETED'
 
 title = models.CharField(max_length=100)
 description = models.TextField(blank=True)
 priority = models.CharField(max_length = 10, choices=Priority.choices, default=Priority.LOW)
 deadline = models.DateTimeField(null=True, blank=True)
 created_at = models.DateTimeField(auto_now_add=True)
 updated_at = models.DateTimeField(auto_now=True)
 status = models.CharField(max_length=20, choices=Status.choices, default=Status.TODO)



# Create your models here.

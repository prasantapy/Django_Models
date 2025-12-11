from django.db import models

# Create your models here.
class Employee(models.Model):
    Ename=models.CharField(max_length=20)
    Email=models.EmailField(max_length=20)
    Age=models.IntegerField()
    
from django.db import models

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    contact = models.EmailField()
    status = models.CharField(max_length=20, default='Active')

    def __str__(self):
        return f"{self.name} - {self.role}"
from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.models import User

class Student(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    age = models.IntegerField()
    phone = models.CharField(
        max_length=10,
        # validators=[RegexValidator(r'^[0-9]{10}$')]
        )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True
    )

class Department(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=100)

class Teacher(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    salary=models.IntegerField()
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

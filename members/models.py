from django.db import models
from datetime import date

# Create your models here.

class Member(models.Model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    email = models.EmailField(default='example@123gmail.com')
    department = models.CharField(max_length=255 ,default="General")
    salary = models.IntegerField(default=0)
    joined_date = models.DateField(default=date.today)

    def __str__(self):
        return f"{self.firstname}{self.lastname}" 


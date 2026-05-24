from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100)
    department=models.CharField(max_length=100)
    salary=models.IntegerField()

    def __str__(self):
        return '{}'.format(self.name)

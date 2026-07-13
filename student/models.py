from django.db import models

class student(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    fee=models.IntegerField()
    email = models.EmailField(unique=True)

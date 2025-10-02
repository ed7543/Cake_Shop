from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Baker(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    email = models.EmailField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"{self.name} {self.surname}"

class Cake(models.Model):
    name = models.CharField(max_length=50);
    price = models.IntegerField();
    weight = models.IntegerField();
    description = models.CharField(max_length=500)
    image = models.ImageField(upload_to='cakes/')
    baker = models.ForeignKey(Baker, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
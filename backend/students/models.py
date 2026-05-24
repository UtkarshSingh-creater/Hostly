from django.db import models

# Create your models here.
from accounts.models import User

class Student(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    roll_number=models.CharField(max_length=20)
    branch=models.CharField(max_length=100)
    year=models.IntegerField()
    phone=models.CharField(max_length=15)
    guardian_name=models.CharField(max_length=100)
    guardian_phone=models.CharField(max_length=15)

    def __str__(self):
        return self.user.username

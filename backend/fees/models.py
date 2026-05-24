from django.db import models

# Create your models here.
from students.models import Student 

class Fee(models.Model):

    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    paid=models.BooleanField(default=False)
    payment_date=models.DateField(null=True,blank=True)

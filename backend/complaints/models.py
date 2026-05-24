from django.db import models

# Create your models here.
from students.models import Student

class Complaint(models.Model):

    STATUS_CHOICES=(
        ('Pending','Pending'),
        ('Resolved','Resolved'),
    )

    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    title=models.CharField(max_length=255)
    description=models.TextField()
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='Pending')

    def __str__(self):
        return self.title

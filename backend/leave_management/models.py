from django.db import models

# Create your models here.
from students.models import Student

class Leave(models.Model):

    STATUS_CHOICES=(
        ('Pending','Pending'),
        ('Approved','Approved'),
        ('Rejected','Rejected'),
    )

    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    reason=models.TextField()
    from_date=models.DateField()
    to_date=models.DateField()
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='Pending')
    

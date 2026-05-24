from django.db import models

# Create your models here.

class Room(models.Model):
    
    room_number=models.CharField(max_length=10)
    capacity=models.IntegerField()
    occupied_beds=models.IntegerField(default=0)

    def __str__(self):
        return self.room_number


from django.db import models

class Bus(models.Model):
    bus_name = models.CharField(max_length=100)
    from_city = models.CharField(max_length=100)
    to_city = models.CharField(max_length=100)
    departure_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    price = models.IntegerField()
    seats_available = models.IntegerField()

    def __str__(self):
        return self.bus_name

# Create your models here.

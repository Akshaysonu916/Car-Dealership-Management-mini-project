from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# Vehicle Management

class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    color = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    fuel_type = models.CharField(max_length=50)
    transmission = models.CharField(max_length=50)
    status = models.CharField(max_length=20, default="Available")

    def __str__(self):
        return self.brand + " " + self.model


# Service Management

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


# Service Booking

class ServiceBooking(models.Model):
    customer = models.ForeignKey(User, on_delete=models.PROTECT)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    vehicle_details = models.CharField(max_length=200)
    registration_number = models.CharField(max_length=20)
    booking_date = models.DateField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return self.customer.username


# Sales Management

class Sale(models.Model):
    vehicle = models.OneToOneField(Vehicle, on_delete=models.PROTECT)
    customer = models.ForeignKey(User, on_delete=models.PROTECT)
    sale_price = models.DecimalField(max_digits=12, decimal_places=2)
    sale_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.vehicle)
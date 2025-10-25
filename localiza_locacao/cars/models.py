from django.db import models

class Car(models.Model):
    
    license_plate = models.CharField(max_length=8, unique=True)
    model_name = models.CharField(max_length=100)
    make = models.CharField(max_length=100)
    year = models.IntegerField()
    
    
    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Rented', 'Rented'),
        ('In Inspection', 'In Inspection'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available',
    )
    
    def __str__(self):
        return f"{self.make} {self.model_name} ({self.license_plate})"

class Rental(models.Model):
    
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    
    
    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField()
    
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rental of {self.car.model_name} for {self.customer_name}"
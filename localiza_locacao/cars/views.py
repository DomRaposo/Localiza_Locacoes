from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Car, Rental
from .forms import RentalForm
from django.contrib import messages 


def car_list(request):
    available_cars = Car.objects.filter(status='Available')
    context = {'cars': available_cars}
    return render(request, 'cars/car_list.html', context)


def rent_car_view(request, car_id):
    car = get_object_or_404(Car, pk=car_id)


    if car.status != 'Available':
        messages.error(request, f"The car {car.model_name} is not available for rent.")
        return redirect('cars:car_list')
    

    if request.method == 'POST':
        form = RentalForm(request.POST)
        if form.is_valid():
            
            rental_instance = form.save(commit=False)
            
            
            rental_instance.car = car
            
            
            rental_instance.save()
            
           
            car.status = 'Rented'
            car.save()
            
            messages.success(request, "Car successfully rented!")
           
            return redirect('cars:car_list')
    else:
        
        form = RentalForm()

    context = {
        'car': car,
        'form': form
    }
    return render(request, 'cars/rent_car_form.html', context)


def return_car_view(request, rental_id):
    
    try:
        rental = get_object_or_404(Rental, pk=rental_id)
    except Exception as e:
        pass

   
    car = rental.car 

    car.status = "In inspection"
    car.save()

    
    messages.success(request, f"Car {car.license_plate} returned successfully and is now Available.")
    return redirect('cars:car_list')

def active_rentals(request):
    rentals = Rental.objects.all().order_by('-registered_at')
    context = {'rentals': rentals}
    return render(request, 'cars/active_rentals.html', context)
# cars/urls.py
from django.urls import path
from . import views

app_name = 'cars'

urlpatterns = [
    
    path('', views.car_list, name='car_list'),
    
    
    path('rent/<int:car_id>/', views.rent_car_view, name='rent_car'),
    
   
    path('rentals/', views.active_rentals, name='active_rentals'), 
    
   
    path('return/<int:rental_id>/', views.return_car_view, name='return_car'),
]
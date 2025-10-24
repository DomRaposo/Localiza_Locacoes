# cars/urls.py
from django.urls import path
from . import views

app_name = 'cars'

urlpatterns = [
    
    path('', views.car_list, name='car_list'),
    
    path('rent/<int:car_id>/', views.rent_car_view, name='rent_car'),
]
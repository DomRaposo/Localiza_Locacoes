from django.contrib import admin
from .models import Car, Rental


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    # Personalização opcional para o Admin
    list_display = ('license_plate', 'make', 'model_name', 'status', 'year')
    list_filter = ('status', 'make', 'year')
    search_fields = ('license_plate', 'model_name')


admin.site.register(Rental)
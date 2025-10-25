from django import forms
from .models import Rental
from django.core.exceptions import ValidationError 
from django.utils import timezone 

class RentalForm(forms.ModelForm):

    start_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))

    class Meta:
        model = Rental

        fields = ["customer_name", "customer_email", "start_date", "end_date"]


def clean(self):
    cleaned_data = super().clean()

    start_date = cleaned_data.get("start_date")
    end_date = cleaned_data.get("end_date")

    if start_date and start_date < timezone.now().date():
        self.add_error(
                'start_date', 
                "A data de retirada não pode ser no passado."
            )

    if start_date and end_date:
            if end_date < start_date:
               
                self.add_error(
                    'end_date',
                    "A data de devolução não pode ser anterior à data de retirada."
                )
        
    return cleaned_data

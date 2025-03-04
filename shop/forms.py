from django import forms
from .models import Booking
from datetime import date
from .models import Booking, CableProduct, RouterProduct

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'booking_date', 'location', 'eircode', 'phone_number']
        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'min': date.today().isoformat()}),
        }
        

class CableProductForm(forms.ModelForm):
    class Meta:
        model = CableProduct
        fields = ['name', 'price', 'category', 'max_speed', 'max_bandwidth', 'shielding', 'official_standard', 'img']



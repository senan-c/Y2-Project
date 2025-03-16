from django import forms
from .models import Booking
from datetime import date
from .models import Booking, CableProduct, RouterProduct, CableReview, RouterReview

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
        fields = ['name', 'price', 'category', 'max_speed', 'max_bandwidth', 'shielding', 'official_standard', 'img', 'stock']


class RouterProductForm(forms.ModelForm):
    class Meta:
        model = RouterProduct
        fields = ['name', 'price', 'connectivity_type', 'num_of_ports', 'transfer_rate', 'frequency_band', 'lan_port_bandwidth', 'max_upstream_rate', 'security_protocol', 'frequency', 'operate_system', 'antenna_type', 'cable_recommendation', 'img', 'stock']


class CableReviewForm(forms.ModelForm):
    class Meta:
        model = CableReview
        fields = ["review"]


class RouterReviewForm(forms.ModelForm):
    class Meta:
        model = RouterReview
        fields = ["review"]

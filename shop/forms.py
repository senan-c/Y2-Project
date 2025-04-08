from django import forms
from datetime import date, time  # Import 'time' explicitly
from .models import Booking, CableProduct, RouterProduct, CableReview, RouterReview
from bootstrap_datepicker_plus.widgets import TimePickerInput

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'booking_date', 'booking_time', 'location', 'eircode', 'phone_number']
        widgets = {
            'booking_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'min': date.today().isoformat()
            }),
            'booking_time': TimePickerInput(
                options={
                    "stepping": 15,  # 15-minute intervals
                    "format": "HH:mm",  # 24-hour format
                }
            ),
        }

    def clean_booking_time(self):
        booking_time = self.cleaned_data.get('booking_time')

        # Check if booking_time is None
        if booking_time is None:
            raise forms.ValidationError("Booking time is required.")

        start_time = time(9, 0)  # 9:00 AM
        end_time = time(18, 0)  # 6:00 PM

        if booking_time < start_time or booking_time > end_time:
            raise forms.ValidationError("Booking time must be between 9:00 AM and 6:00 PM.")
        return booking_time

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

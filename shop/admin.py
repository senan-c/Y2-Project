from django.contrib import admin
from .models import CableProduct, Booking

class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'booking_date', 'location', 'eircode', 'phone_number']
    list_editable = ['booking_date', 'location', 'eircode', 'phone_number']
    list_per_page = 10

admin.site.register(CableProduct)
admin.site.register(Booking, BookingAdmin)
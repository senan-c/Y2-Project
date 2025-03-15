from django.contrib import admin
from .models import CableProduct, Booking, Category, RouterProduct, CableReview

class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'booking_date', 'location', 'eircode', 'phone_number']
    list_editable = ['booking_date', 'location', 'eircode', 'phone_number']
    list_per_page = 10

admin.site.register(CableProduct)
admin.site.register(RouterProduct)
admin.site.register(Category)
admin.site.register(Booking, BookingAdmin)
admin.site.register(CableReview)

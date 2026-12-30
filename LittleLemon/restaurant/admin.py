from django.contrib import admin
from .models import MenuItem, Booking
@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("title", "price", "inventory")
    search_fields = ("title",)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("first_name", "user", "reservation_date", "no_of_guests")
    list_filter = ("reservation_date",)

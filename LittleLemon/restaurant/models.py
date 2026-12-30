from django.conf import settings
from django.db import models

class MenuItem(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookings")
    first_name = models.CharField(max_length=80)
    reservation_date = models.DateTimeField()
    no_of_guests = models.PositiveSmallIntegerField(default=1)
    comments = models.CharField(max_length=500, blank=True)

    class Meta:
        ordering = ["reservation_date"]

    def __str__(self):
        return f"{self.first_name} - {self.reservation_date:%Y-%m-%d %H:%M}"

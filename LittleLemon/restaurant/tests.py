from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from .models import MenuItem, Booking

class WebsiteTests(TestCase):
    def test_home_page_serves_html(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Little Lemon")

    def test_registration_page_loads(self):
        response = self.client.get("/accounts/register/")
        self.assertEqual(response.status_code, 200)

class MenuAPITests(APITestCase):
    def test_list_menu(self):
        MenuItem.objects.create(title="Greek Salad", price="12.50", inventory=10)
        response = self.client.get("/api/menu/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_guest_cannot_create_menu_item(self):
        response = self.client.post("/api/menu/", {"title":"Pasta","price":"15.00","inventory":5})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_staff_can_create_menu_item(self):
        staff = User.objects.create_user(username="manager", password="StrongPass123", is_staff=True)
        self.client.force_authenticate(user=staff)
        response = self.client.post("/api/menu/", {"title":"Pasta","price":"15.00","inventory":5})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

class BookingAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="guest", password="StrongPass123")
        self.client.force_authenticate(user=self.user)

    def test_authenticated_user_can_create_booking(self):
        response = self.client.post("/api/bookings/", {
            "first_name":"Monika", "reservation_date":"2027-01-15T13:30:00Z",
            "no_of_guests":2, "comments":"Window seat"
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)

    def test_guest_cannot_view_bookings(self):
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/bookings/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

class RegistrationAPITests(APITestCase):
    def test_registration_creates_user(self):
        response = self.client.post("/api/register/", {
            "username":"newguest", "email":"guest@example.com", "password":"StrongPass123"
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="newguest").exists())

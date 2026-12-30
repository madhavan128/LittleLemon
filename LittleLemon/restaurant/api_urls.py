from django.urls import path
from rest_framework.routers import DefaultRouter
from .api_views import MenuItemViewSet, BookingViewSet, RegisterAPIView, CurrentUserAPIView
router = DefaultRouter()
router.register("menu", MenuItemViewSet, basename="menu")
router.register("bookings", BookingViewSet, basename="booking")
urlpatterns = [
    path("register/", RegisterAPIView.as_view(), name="api-register"),
    path("me/", CurrentUserAPIView.as_view(), name="api-me"),
] + router.urls

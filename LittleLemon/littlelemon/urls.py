from django.contrib import admin
from django.urls import path, include
from restaurant import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("menu-page/", views.menu_page, name="menu-page"),
    path("book/", views.booking_page, name="booking-page"),
    path("accounts/register/", views.register_page, name="register"),
    path("accounts/login/", views.login_page, name="login"),
    path("accounts/logout/", views.logout_page, name="logout"),
    path("api/", include("restaurant.api_urls")),
]

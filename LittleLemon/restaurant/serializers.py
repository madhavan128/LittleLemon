from django.contrib.auth.models import User
from rest_framework import serializers
from .models import MenuItem, Booking

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ["id", "title", "price", "inventory"]

class BookingSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Booking
        fields = ["id", "user", "first_name", "reservation_date", "no_of_guests", "comments"]
        read_only_fields = ["id", "user"]

    def validate_no_of_guests(self, value):
        if value < 1 or value > 20:
            raise serializers.ValidationError("Guest count must be between 1 and 20.")
        return value

class RegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

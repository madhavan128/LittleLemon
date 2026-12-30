from rest_framework import viewsets, generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .models import MenuItem, Booking
from .serializers import MenuItemSerializer, BookingSerializer, RegistrationSerializer

class IsStaffOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS or (
            request.user and request.user.is_authenticated and request.user.is_staff
        )

class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all().order_by("id")
    serializer_class = MenuItemSerializer
    permission_classes = [IsStaffOrReadOnly]
    search_fields = ["title"]
    ordering_fields = ["title", "price"]
    filterset_fields = ["title"]

class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Booking.objects.select_related("user").all()
        if self.request.user.is_staff:
            return qs
        return qs.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def perform_update(self, serializer):
        booking = self.get_object()
        if not self.request.user.is_staff and booking.user_id != self.request.user.id:
            raise permissions.PermissionDenied("You can only change your own bookings.")
        serializer.save()

    def perform_destroy(self, instance):
        if not self.request.user.is_staff and instance.user_id != self.request.user.id:
            raise permissions.PermissionDenied("You can only delete your own bookings.")
        instance.delete()

class RegisterAPIView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.AllowAny]

class CurrentUserAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({"id": request.user.id, "username": request.user.username, "email": request.user.email})

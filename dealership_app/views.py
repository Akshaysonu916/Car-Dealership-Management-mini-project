from django.shortcuts import render
from dealership_app.serializers import UserSerializer,VehicleSerializer,ServiceSerializer,ServiceBookingSerializer,SaleSerializer,SaleUpdateSerializer
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,ListAPIView,DestroyAPIView
from rest_framework import authentication, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from dealership_app.models import Vehicle,Service,ServiceBooking,Sale
from rest_framework.filters import SearchFilter
from rest_framework.exceptions import PermissionDenied
from rest_framework.exceptions import ValidationError
from django.db import transaction

# Create your views here.


# User Registration

class UserCreateView(CreateAPIView):
    serializer_class = UserSerializer


# vehicle creation and  list view

class VehicleCreateListView(CreateAPIView, ListAPIView):
    serializer_class = VehicleSerializer
    queryset = Vehicle.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    filter_backends = [SearchFilter]

    search_fields = ['brand','model','year','color','price','fuel_type','transmission','status']

    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.IsAdminUser()]

        return [permissions.IsAuthenticated()]


# vehicle retrive view

class VehicleDetailView(RetrieveAPIView):
    serializer_class = VehicleSerializer
    queryset = Vehicle.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    lookup_url_kwarg = "id"


# vehicle update view

class VehicleUpdateView(UpdateAPIView):
    serializer_class = VehicleSerializer
    queryset = Vehicle.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    lookup_url_kwarg = "id"


# vehicle delete view

class VehicleDeleteView(DestroyAPIView):
    serializer_class = VehicleSerializer
    queryset = Vehicle.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    lookup_url_kwarg = "id"


# Service Creation View

class ServiceCreateView(CreateAPIView):
    serializer_class = ServiceSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]


# Service Listing View

class ServiceListView(ListAPIView):
    serializer_class = ServiceSerializer
    queryset = Service.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [SearchFilter]
    search_fields = ['name', 'description', 'price']

# Service Retrieve View

class ServiceDetailView(RetrieveAPIView):
    serializer_class = ServiceSerializer
    queryset = Service.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    lookup_url_kwarg = "id"

# Service Delete View

class ServiceDeleteView(DestroyAPIView):
    serializer_class = ServiceSerializer
    queryset = Service.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    lookup_url_kwarg = "id"


# Service Booking Creation View

class ServiceBookingCreateView(CreateAPIView):
    serializer_class = ServiceBookingSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        if self.request.user.is_staff:
            raise permissions.PermissionDenied(
                "Only customers can book services."
            )

        return serializer.save(customer=self.request.user)


# Customer Booking List View

class ServiceBookingListView(ListAPIView):
    serializer_class = ServiceBookingSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ServiceBooking.objects.filter(
            customer=self.request.user
        )

# Customer Booking Retrieve View

class ServiceBookingDetailView(RetrieveAPIView):
    serializer_class = ServiceBookingSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    lookup_url_kwarg = "id"

    def get_queryset(self):
        return ServiceBooking.objects.filter(
            customer=self.request.user
        )


# Customer Booking Cancellation View

class ServiceBookingCancelView(UpdateAPIView):
    serializer_class = ServiceBookingSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    lookup_url_kwarg = "id"
    http_method_names = ["patch", "options"]

    def get_queryset(self):
        return ServiceBooking.objects.filter(
            customer=self.request.user
        )

    def update(self, request, *args, **kwargs):
        booking = self.get_object()

        if booking.status not in ["Pending", "Confirmed"]:
            raise ValidationError("This booking cannot be cancelled.")

        booking.status = "Cancelled"
        booking.save(update_fields=["status"])

        serializer = self.get_serializer(booking)
        return Response(serializer.data)


class SaleCreateView(CreateAPIView):
    serializer_class = SaleSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]

    def perform_create(self, serializer):
        vehicle = serializer.validated_data.get("vehicle")
        customer = serializer.validated_data.get("customer")
        sale_price = serializer.validated_data.get("sale_price")

        if vehicle.status != "Available":
            raise ValidationError("Vehicle is not available")

        if customer.is_staff:
            raise ValidationError("Select a valid customer")

        if sale_price <= 0:
            raise ValidationError("Invalid sale price")

        serializer.save()

        vehicle.status = "Sold"
        vehicle.save()


class SaleListView(ListAPIView):
    serializer_class = SaleSerializer
    queryset = Sale.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]


# Sales Retrieve View

class SaleDetailView(RetrieveAPIView):
    serializer_class = SaleSerializer
    queryset = Sale.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    lookup_url_kwarg = "id"


# Sales Update View

class SaleUpdateView(UpdateAPIView):
    serializer_class = SaleUpdateSerializer
    queryset = Sale.objects.all()
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    lookup_url_kwarg = "id"


# Customer Purchase History View

class CustomerPurchaseHistoryView(ListAPIView):
    serializer_class = SaleSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Sale.objects.filter(customer=self.request.user)
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Vehicle, Service, ServiceBooking, Sale


# User Serializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


# Vehicle Serializer

class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = '__all__'


# Service Serializer

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'


# Service Booking Serializer

class ServiceBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceBooking
        fields = '__all__'
        read_only_fields = ['customer', 'status']


# Sale Serializer

class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = '__all__'


class SaleUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = ['customer', 'sale_price']

    def validate_sale_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Invalid sale price")
        return value

    def validate_customer(self, value):
        if value.is_staff:
            raise serializers.ValidationError("Select a valid customer")
        return value
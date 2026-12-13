from django.contrib import admin
from .models import Vehicle, Service, ServiceBooking, Sale

# Register your models here.

admin.site.register(Vehicle)
admin.site.register(Service)
admin.site.register(ServiceBooking)
admin.site.register(Sale)
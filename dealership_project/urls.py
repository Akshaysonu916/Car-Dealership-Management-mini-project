"""
URL configuration for dealership_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from dealership_app import views
from rest_framework.authtoken import views as authView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register', views.UserCreateView.as_view(),name="user_create"),
    path('token', authView.obtain_auth_token,name="token_create"),
    path("vehicle", views.VehicleCreateListView.as_view(),name="add_vehicle"),
    path("vehicle/<int:id>", views.VehicleDetailView.as_view(),name="vehicle_detail"),
    path("vehicle/update/<int:id>", views.VehicleUpdateView.as_view(),name="vehicle_update"),
    path("vehicle/delete/<int:id>", views.VehicleDeleteView.as_view(),name="vehicle_delete"),
    path("service", views.ServiceCreateView.as_view(), name="service_create"),
    path("service/list", views.ServiceListView.as_view(), name="service_list"),
    path("service/<int:id>", views.ServiceDetailView.as_view(), name="service_detail"),
    path("service/delete/<int:id>", views.ServiceDeleteView.as_view(), name="service_delete"),
    path("booking", views.ServiceBookingCreateView.as_view(), name="booking_create"),
    path("booking/list", views.ServiceBookingListView.as_view(), name="booking_list"),
    path("booking/<int:id>", views.ServiceBookingDetailView.as_view(), name="booking_detail"),
    path("booking/cancel/<int:id>", views.ServiceBookingCancelView.as_view(), name="booking_cancel"),
    path("sale", views.SaleCreateView.as_view(), name="sale_create"),
    path("sale/list", views.SaleListView.as_view(), name="sale_list"),
    path("sale/<int:id>", views.SaleDetailView.as_view(), name="sale_detail"),
    path("sale/update/<int:id>", views.SaleUpdateView.as_view(), name="sale_update"),
    path("sale/history", views.CustomerPurchaseHistoryView.as_view(), name="purchase_history"),
]

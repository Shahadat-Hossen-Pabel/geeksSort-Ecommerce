from django.urls import path, include
from .views import (
	vendor_details, 
	)



urlpatterns = [
    path('vendor/<int:id>/', vendor_details, name='vendor_details'),
]

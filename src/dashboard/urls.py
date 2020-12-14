from django.urls import path, include
from .views import (
	dashboard_home, 
	product_list, 
	vendor_list,
	user_list
	)



urlpatterns = [
    path('dashboard/', dashboard_home, name='dashboard_home'),
    path('dashboard/products/', product_list, name='product_list'),
    path('dashboard/vendors/', vendor_list, name='vendor_list'),
    path('dashboard/uses/', user_list, name='user_list'),
]

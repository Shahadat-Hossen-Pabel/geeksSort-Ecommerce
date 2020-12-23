from django.urls import path, include
from .views import (
	dashboard_home, 
	product_list, 
	vendor_list,
	user_list,
	my_pending_orders,
	my_products,
	create_my_product,
	update_my_product,
	category_list,
	my_orders,
	my_orders_details,
	)



urlpatterns = [
    path('dashboard/', dashboard_home, name='dashboard_home'),
    #seller
    path('dashboard/pending-order-list/', my_pending_orders, name='my_pending_orders'),
    path('dashboard/my-product/', my_products, name='my_products'),
    path('dashboard/my-product/create/', create_my_product, name='create_my_product'),
    path('dashboard/my-product/update/<int:id>', update_my_product, name='update_my_product'),
    path('dashboard/my-order/', my_orders, name='my_orders'),
    path('dashboard/my-order/<int:id>/details/', my_orders_details, name='my_orders_details'),
    #superuser
    path('dashboard/products/', product_list, name='product_list'),
    path('dashboard/vendors/', vendor_list, name='vendor_list'),
    path('dashboard/uses/', user_list, name='user_list'),
    path('dashboard/category-list/', category_list, name='category_list'),
]

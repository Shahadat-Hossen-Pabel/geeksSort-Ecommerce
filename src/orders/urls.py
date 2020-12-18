from django.urls import path, include
from .views import (
	cart, 
	update_cart_qty, 
	add_to_cart, 
	remove_form_cart, 
	delivery_info,
	order_summery_and_payment,
	create_or_update_delivery_address_to_payment,
	)


urlpatterns = [
    path('order/remove_form_cart/', remove_form_cart, name='remove_form_cart'),
    path('order/add_to_cart/', add_to_cart, name='add_to_cart'),
    path('order/cart/', cart, name='cart'),
    path('order/order-summery-and-payment-confirmation/', order_summery_and_payment, name='order_summery_and_payment'),
    path('order/delivery-info/', delivery_info, name='delivery_info'),
    path('order/update_cart_qty/', update_cart_qty, name='update_cart_qty'),
    path('order/create_or_update_delivery_address_to_payment/', create_or_update_delivery_address_to_payment, name='create_or_update_delivery_address_to_payment'),
]

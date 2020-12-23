from django.urls import path, include
from .views import (
	cart, 
	update_cart_qty, 
	add_to_cart, 
	remove_form_cart, 
	delivery_info,
	order_summery_and_payment,
	create_order_to_payment,
	# create_order,
	remove_form_cart_by_id,
	cancel_payment,
	successful_payment
	)


urlpatterns = [
    path('order/remove_form_cart/', remove_form_cart, name='remove_form_cart'),
    path('order/add_to_cart/', add_to_cart, name='add_to_cart'),
    path('order/cart/', cart, name='cart'),
    path('order/<int:id>/payment-and-order-confirmation/', order_summery_and_payment, name='order_summery_and_payment'),
    path('order/delivery-info/', delivery_info, name='delivery_info'),
    path('order/update_cart_qty/', update_cart_qty, name='update_cart_qty'),
    path('order/create_order_to_payment/', create_order_to_payment, name='create_order_to_payment'),
    # path('order/create_order/cart/<int:cart_id>/', create_order, name='create_order'),
    path('order/cancel_payment/<int:id>/', cancel_payment, name='cancel_payment'),
    path('order/successful_payment/<int:id>/', successful_payment, name='successful_payment'),
    path('order/remove_form_cart_by_id/<int:id>/', remove_form_cart_by_id, name='remove_form_cart_by_id'),
]

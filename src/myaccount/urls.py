from django.urls import path, include
from .views import myaccount, order_history, order_details, product_wish_list



urlpatterns = [
    path('myaccount/profile/', myaccount, name='myaccount'),
    path('myaccount/wishlist/', product_wish_list, name='product_wish_list'),
    path('myaccount/order-history/', order_history, name='order_history'),
    path('myaccount/<int:id>/order-details/', order_details, name='order_details'),
]

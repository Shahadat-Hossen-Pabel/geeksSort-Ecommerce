from django.urls import path, include
from .views import myaccount, order_history, order_details



urlpatterns = [
    path('myaccount/profile/', myaccount, name='myaccount'),
    path('myaccount/order-history/', order_history, name='order_history'),
    path('myaccount/<int:id>/order-details/', order_details, name='order_details'),
]

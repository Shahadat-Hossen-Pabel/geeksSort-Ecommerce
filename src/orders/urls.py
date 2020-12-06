from django.urls import path, include
from .views import cart, review_cart


urlpatterns = [
    path('order/cart/', cart, name='cart'),
    path('order/review-cart/', review_cart, name='review_cart'),
]

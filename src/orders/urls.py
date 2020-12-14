from django.urls import path, include
from .views import cart, review_cart, add_to_cart, remove_form_cart, update_cart_qty


urlpatterns = [
    path('order/remove_form_cart/', remove_form_cart, name='remove_form_cart'),
    path('order/add_to_cart/', add_to_cart, name='add_to_cart'),
    path('order/cart/', cart, name='cart'),
    path('order/review-cart/', review_cart, name='review_cart'),
    path('order/update_cart_qty/', update_cart_qty, name='update_cart_qty'),
]

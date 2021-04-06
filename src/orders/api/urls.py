from django.urls import path, include
from .views import add_to_cart, remove_form_cart, cart_products_api

urlpatterns = [
    path('add_to_cart/', add_to_cart, name="api-add_to_cart"),
    path('remove_form_cart/', remove_form_cart, name="api-remove_form_cart"),
    path('cart_products_api/<int:id>/', cart_products_api, name="api_cart_products_api"),

]
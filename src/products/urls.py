from django.urls import path, include
from .views import product_details



urlpatterns = [
    path('product/<slug:slug>/', product_details, name='product_details')
]

from django.urls import path, include
from .views import (
	product_details, 
	category_details, 
	sub_category_details, 
	product_category_details
	)



urlpatterns = [
    path('product/<slug:slug>/', product_details, name='product_details'),
    path('product/category/<slug:slug>/', category_details, name='category_details'),
    path('product/subcategory/<slug:slug>/', sub_category_details, name='sub_category_details'),
    path('product/product-category/<slug:slug>/', product_category_details, name='product_category_details'),
]

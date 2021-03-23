from django.urls import path
from .views import (
	HomeView, 
	ProductDetailsView, 
	ProductCategoryDetailsView,
	ProductSubCategoryDetailsView,
	ProductInnerCategoryDetailsView
	)

urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('product/details/<int:pk>/', ProductDetailsView.as_view(), name='product_details'),
    path('product/cat/details/<int:pk>/', ProductCategoryDetailsView.as_view(), name='cat_details'),
    path('product/sub_cat/details/<int:pk>/', ProductSubCategoryDetailsView.as_view(), name='subcat_details'),
    path('product/inner_cat/details/<int:pk>/', ProductInnerCategoryDetailsView.as_view(), name='innercat_details'),
]
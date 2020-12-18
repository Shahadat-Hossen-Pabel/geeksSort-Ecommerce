from django.urls import path
from .views import HomeView, ProductDetailsView

urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('product/details/<int:pk>/', ProductDetailsView.as_view(), name='home'),
]
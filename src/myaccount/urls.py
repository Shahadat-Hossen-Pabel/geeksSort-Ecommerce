from django.urls import path, include
from .views import myaccount



urlpatterns = [
    path('myaccount/profile/', myaccount, name='myaccount')
]

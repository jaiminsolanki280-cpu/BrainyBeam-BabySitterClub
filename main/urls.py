from django.urls import path
from . import views

urlpatterns = [
    path('', views.customer_register, name='customer_register'),
    path(
        'register/',
        views.customer_register,
        name='customer_register'
    ),
]
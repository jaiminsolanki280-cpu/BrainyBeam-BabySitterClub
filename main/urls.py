from django.urls import path
from . import views

urlpatterns = [

    # Public landing page
    path('', views.home, name='home'),

    # Customer Registration
    path(
        'register/',
        views.customer_register,
        name='customer_register'
    ),

    # Customer Login
    path(
        'login/',
        views.customer_login,
        name='customer_login'
    ),

    # Customer dashboard
    path(
        'account/',
        views.customer_dashboard,
        name='customer_dashboard'
    ),

    # Customer Logout
    path(
        'logout/',
        views.customer_logout,
        name='customer_logout'
    ),

]
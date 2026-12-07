from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .forms import CustomerRegistrationForm
from .models import Booking, Customer


def home(request):
    return render(request, 'main/home.html')


# CUSTOMER REGISTRATION
def customer_register(request):

    if request.user.is_authenticated:
        return redirect('customer_dashboard')

    if request.method == 'POST':

        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Your account has been created successfully! Please login."
            )

            return redirect('customer_login')

    else:
        form = CustomerRegistrationForm()

    return render(
        request,
        'main/customer_register.html',
        {'form': form}
    )


# CUSTOMER LOGIN
def customer_login(request):

    if request.user.is_authenticated:
        return redirect('customer_dashboard')

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email__iexact=email)
            username = user.username

        except User.DoesNotExist:
            username = None

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_staff:
                messages.error(request, "Admin accounts cannot login here.")
                return redirect('customer_login')

            login(request, user)

            messages.success(request, "Login successful!")

            return redirect('customer_dashboard')

        else:
            messages.error(request, "Invalid email or password.")

    return render(request, 'main/customer_login.html')


@login_required(login_url='customer_login')
def customer_dashboard(request):
    customer = Customer.objects.filter(user=request.user).first()
    bookings = (
        Booking.objects.filter(customer=customer)
        .select_related('sitter', 'category', 'pricing_plan')
        .order_by('-created_at')[:5]
        if customer else Booking.objects.none()
    )

    return render(request, 'main/customer_dashboard.html', {
        'customer': customer,
        'bookings': bookings,
        'booking_count': customer.bookings.count() if customer else 0,
    })


# CUSTOMER LOGOUT
def customer_logout(request):

    logout(request)

    messages.success(request, "You have been logged out successfully.")

    return redirect('customer_login')
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomerRegistrationForm


def customer_register(request):

    if request.method == 'POST':

        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your account has been created successfully!"
            )

            return redirect('customer_register')

    else:
        form = CustomerRegistrationForm()

    return render(
        request,
        'main/customer_register.html',
        {'form': form}
    )
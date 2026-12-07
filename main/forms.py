from django import forms
from django.contrib.auth.models import User
from .models import Customer


class CustomerRegistrationForm(forms.ModelForm):

    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    )

    class Meta:
        model = Customer

        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'address',
            'city',
            'state',
            'pincode',
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email address'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Mobile number'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter your address', 'rows': 3}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City'}),
            'state': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'State'}),
            'pincode': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Pincode'}),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if Customer.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email address is already registered.")

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email address is already registered.")

        return email

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        if Customer.objects.filter(phone__iexact=phone).exists():
            raise forms.ValidationError("This mobile number is already registered.")

        return phone

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Passwords do not match.")

        return cleaned_data

    def save(self, commit=True):

        customer = super().save(commit=False)

        email = self.cleaned_data['email']
        password = self.cleaned_data['password']

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        customer.user = user

        if commit:
            customer.save()

        return customer
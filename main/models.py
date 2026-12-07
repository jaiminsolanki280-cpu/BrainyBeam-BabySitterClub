from django.db import models
from django.contrib.auth.models import User


# ==========================================
# CUSTOMER MODEL
# ==========================================

class Customer(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='customer_profile',
        null=True,
        blank=True
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# ==========================================
# SITTER MODEL
# ==========================================

class Sitter(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='sitter_profile'
    )

    name = models.CharField(max_length=150)
    mobile = models.CharField(max_length=15)
    address = models.TextField()

    experience = models.PositiveIntegerField(default=0)

    is_available = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# ==========================================
# CARETAKER MEMBERS MODEL
# ==========================================

class CareTakerMembers(models.Model):

    sitter = models.ForeignKey(
        Sitter,
        on_delete=models.CASCADE,
        related_name='caretaker_members'
    )

    member_name = models.CharField(max_length=150)
    email = models.EmailField(blank=True, null=True)
    mobile = models.CharField(max_length=15)

    relationship = models.CharField(max_length=100)
    address = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member_name} - {self.sitter.name}"
    
# ==========================================
# SITTERS CATEGORY MODEL
# ==========================================

class SittersCategory(models.Model):

    name = models.CharField(max_length=150)

    type = models.CharField(max_length=100)

    image = models.ImageField(
        upload_to='sitters_categories/',
        blank=True,
        null=True
    )

    description = models.TextField()

    content_points = models.TextField(
        blank=True,
        null=True,
        help_text="Enter content points separated by new lines."
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# ==========================================
# PLAN PRICE MODEL
# ==========================================

class PlanPrice(models.Model):

    sitter_category = models.ForeignKey(
        SittersCategory,
        on_delete=models.CASCADE,
        related_name='plans'
    )

    plan_name = models.CharField(max_length=150)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    duration = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.plan_name} - ₹{self.price}"
    
# ==========================================
# BOOKING MODEL
# ==========================================

class Booking(models.Model):
    LOCATION_CHOICES = [
    ('Ahmedabad', 'Ahmedabad'),
    ('Sanand', 'Sanand'),
    ('Gandhinagar', 'Gandhinagar'),
    ('Surat', 'Surat'),
    ('Vadodara', 'Vadodara'),
    ('Rajkot', 'Rajkot'),
    ('Anand', 'Anand'),
    ('Mehsana', 'Mehsana'),
    ('Other', 'Other'),
]

    BOOKING_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]

    PAYMENT_METHOD = [
        ('cash', 'Cash'),
        ('online', 'Online'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    sitter = models.ForeignKey(
        Sitter,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    category = models.ForeignKey(
        SittersCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='bookings'
    )

    pricing_plan = models.ForeignKey(
        PlanPrice,
        on_delete=models.SET_NULL,
        null=True,
        related_name='bookings'
    )

    location = models.CharField(
    max_length=150,
    choices=LOCATION_CHOICES)
    
    start_date = models.DateField()

    end_date = models.DateField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD,
        default='online'
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='pending'
    )

    booking_status = models.CharField(
        max_length=20,
        choices=BOOKING_STATUS,
        default='pending'
    )

    transaction_id = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.customer}"


from django.contrib import admin
from .models import (
    Customer,
    Sitter,
    CareTakerMembers,
    SittersCategory,
    PlanPrice,
    Booking,
)


# ==========================================
# CUSTOMER ADMIN
# ==========================================

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'email',
        'phone',
        'city',
        'created_at',
    )

    search_fields = (
        'first_name',
        'last_name',
        'email',
        'phone',
    )

    list_filter = (
        'city',
        'state',
    )


# ==========================================
# SITTER ADMIN
# ==========================================

@admin.register(Sitter)
class SitterAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'user',
        'mobile',
        'experience',
        'is_available',
        'is_active',
        'created_at',
    )

    search_fields = (
        'name',
        'user__username',
        'user__email',
        'mobile',
    )

    list_filter = (
        'is_available',
        'is_active',
        'experience',
    )


# ==========================================
# CARETAKER MEMBERS ADMIN
# ==========================================

@admin.register(CareTakerMembers)
class CareTakerMembersAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'member_name',
        'sitter',
        'email',
        'mobile',
        'relationship',
        'created_at',
    )

    search_fields = (
        'member_name',
        'email',
        'mobile',
        'sitter__name',
    )

    list_filter = (
        'relationship',
        'created_at',
    )

    list_select_related = (
        'sitter',
    )


# ==========================================
# SITTERS CATEGORY ADMIN
# ==========================================

@admin.register(SittersCategory)
class SittersCategoryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'type',
        'is_active',
        'created_at',
    )

    search_fields = (
        'name',
        'type',
        'description',
    )

    list_filter = (
        'type',
        'is_active',
        'created_at',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = (
        '-created_at',
    )


# ==========================================
# PLAN PRICE ADMIN
# ==========================================

@admin.register(PlanPrice)
class PlanPriceAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'plan_name',
        'sitter_category',
        'price',
        'duration',
        'is_active',
        'created_at',
    )

    search_fields = (
        'plan_name',
        'sitter_category__name',
    )

    list_filter = (
        'sitter_category',
        'is_active',
        'created_at',
    )

    list_select_related = (
        'sitter_category',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = (
        '-created_at',
    )
    
# ==========================================
# BOOKING ADMIN
# ==========================================

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'sitter',
        'category',
        'pricing_plan',
        'start_date',
        'end_date',
        'price',
        'payment_method',
        'payment_status',
        'booking_status',
        'created_at',
    )

    search_fields = (
        'customer__first_name',
        'customer__last_name',
        'customer__email',
        'customer__phone',
        'sitter__name',
        'transaction_id',
    )

    list_filter = (
        'sitter',
        'customer',
        'booking_status',
        'payment_status',
        'payment_method',
        'start_date',
        'created_at',
    )

    list_select_related = (
        'customer',
        'sitter',
        'category',
        'pricing_plan',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)
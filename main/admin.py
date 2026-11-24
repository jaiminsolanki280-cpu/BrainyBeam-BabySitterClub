from django.contrib import admin
from .models import Customer, Sitter, CareTakerMembers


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

    list_filter = ('city', 'state')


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
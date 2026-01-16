from django.contrib import admin
from .models import Product, Booking, Benefit, Testimonial
from .models import UserProfile


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock_quantity',
                    'is_available', 'created_at']
    list_filter = ['is_available', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['price', 'stock_quantity', 'is_available']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = [
        ('Basic Information', {
            'fields': ['name', 'description', 'price']
        }),
        ('Inventory', {
            'fields': ['stock_quantity', 'is_available']
        }),
        ('Product Details', {
            'fields': ['ingredients', 'benefits', 'image_url']
        }),
        ('Timestamps', {
            'fields': ['created_at', 'updated_at'],
            'classes': ['collapse']
        }),
    ]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'product',
                    'full_name', 'phone', 'status', 'booking_date']
    list_filter = ['status', 'booking_date']
    search_fields = ['full_name', 'email', 'phone']


@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
    list_display = ['title', 'icon']
    search_fields = ['title', 'description']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'location',
                    'rating', 'is_featured', 'created_at']
    list_filter = ['rating', 'is_featured']
    search_fields = ['customer_name', 'location']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'age', 'gender']
    list_filter = ['gender']
    search_fields = ['user__username', 'user__email', 'phone']

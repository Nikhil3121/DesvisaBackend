from django.contrib import admin
from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'created_at')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('-created_at',)

    fieldsets = (
        ('Service Details', {'fields': ('title', 'description', 'category')}),
        ('Pricing & Features', {'fields': ('price_range', 'features')}),
        ('Display', {'fields': ('icon', 'is_active')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
    readonly_fields = ('created_at', 'updated_at')

from django.contrib import admin
from .models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'project_type', 'status', 'created_at')
    list_filter = ('status', 'project_type', 'budget', 'timeline', 'created_at')
    search_fields = ('name', 'email', 'company', 'message')
    ordering = ('-created_at',)

    fieldsets = (
        ('Contact Information', {'fields': ('name', 'email', 'phone', 'company')}),
        ('Project Details', {'fields': ('project_type', 'budget', 'timeline', 'message')}),
        ('Status', {'fields': ('status',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
    readonly_fields = ('created_at', 'updated_at')

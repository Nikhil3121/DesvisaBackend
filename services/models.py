"""
services/models.py
Service model for listing offered services
"""

from django.db import models


class Service(models.Model):
    """Model for services offered by the company"""

    CATEGORY_CHOICES = [
        ('web', 'Web Applications'),
        ('ai', 'AI-Powered Systems'),
        ('saas', 'SaaS Platforms'),
        ('dashboard', 'Custom Dashboards'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='web'
    )
    price_range = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="e.g., $5,000 - $15,000"
    )
    features = models.JSONField(
        default=list,
        blank=True,
        help_text="List of key features"
    )
    icon = models.CharField(
        max_length=50,
        blank=True,
        default="",
        help_text="Emoji or icon name"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Service'
        verbose_name_plural = 'Services'

    def __str__(self):
        return self.title
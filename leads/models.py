"""
leads/models.py
Lead model for project inquiries (lead capture)
"""

from django.db import models


class Lead(models.Model):
    """Model for capturing project inquiries"""

    PROJECT_TYPE_CHOICES = [
        ('web', 'Web Application'),
        ('ai', 'AI-Powered System'),
        ('saas', 'SaaS Platform'),
        ('dashboard', 'Custom Dashboard'),
        ('other', 'Other'),
    ]

    BUDGET_CHOICES = [
        ('startup', 'Under $5,000'),
        ('small', '$5,000 - $15,000'),
        ('medium', '$15,000 - $50,000'),
        ('large', '$50,000 - $100,000'),
        ('enterprise', '$100,000+'),
    ]

    TIMELINE_CHOICES = [
        ('urgent', 'ASAP (1-2 weeks)'),
        ('short', 'Short (1-3 months)'),
        ('medium', 'Medium (3-6 months)'),
        ('long', 'Long (6+ months)'),
    ]

    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('in_progress', 'In Progress'),
        ('converted', 'Converted'),
        ('lost', 'Lost'),
    ]

    # Contact Info
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    company = models.CharField(max_length=255, blank=True, null=True)

    project_type = models.CharField(
        max_length=50,
        choices=PROJECT_TYPE_CHOICES,
        default='other'
    )
    budget = models.CharField(
        max_length=50,
        choices=BUDGET_CHOICES,
        default='medium'
    )
    timeline = models.CharField(
        max_length=50,
        choices=TIMELINE_CHOICES,
        default='medium'
    )
    message = models.TextField()

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='new'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Lead'
        verbose_name_plural = 'Leads'

    def __str__(self):
        return f"{self.name} - {self.project_type}"
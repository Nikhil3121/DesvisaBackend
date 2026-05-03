"""
leads/serializers.py
Serializers for Lead model
"""

from rest_framework import serializers
from .models import Lead


class LeadSerializer(serializers.ModelSerializer):
    """Serializer for Lead model"""

    class Meta:
        model = Lead
        fields = [
            'id',
            'name',
            'email',
            'phone',
            'company',
            'project_type',
            'budget',
            'timeline',
            'message',
            'status',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at']

    def validate_email(self, value):
        """Validate email format"""
        if Lead.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "A lead with this email already exists."
            )
        return value

    def validate_message(self, value):
        """Validate message length"""
        if len(value) < 10:
            raise serializers.ValidationError(
                "Message must be at least 10 characters long."
            )
        return value


class LeadListSerializer(serializers.ModelSerializer):
    """Simplified serializer for listing leads (admin only)"""

    class Meta:
        model = Lead
        fields = [
            'id',
            'name',
            'email',
            'project_type',
            'budget',
            'status',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']
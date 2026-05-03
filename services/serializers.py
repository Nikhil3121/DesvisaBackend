"""
services/serializers.py
Serializers for Service model
"""

from rest_framework import serializers
from .models import Service


class ServiceSerializer(serializers.ModelSerializer):
    """Serializer for Service model"""

    class Meta:
        model = Service
        fields = [
            'id',
            'title',
            'description',
            'category',
            'price_range',
            'features',
            'icon',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
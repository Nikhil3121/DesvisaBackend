"""
accounts/serializers.py
Serializers for User authentication
"""

from rest_framework import serializers
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from .models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    """Serializer for CustomUser model"""

    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'name', 'is_admin', 'created_at']
        read_only_fields = ['id', 'created_at']


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""

    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = CustomUser
        fields = ['email', 'name', 'password', 'password_confirm']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({'password': 'Passwords do not match'})

        if CustomUser.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({'email': 'Email already registered'})

        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')

        user = CustomUser.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=password
        )

        # Create token for user
        Token.objects.create(user=user)

        return user


class LoginSerializer(serializers.Serializer):
    """Serializer for user login"""

    email = serializers.EmailField()
    password = serializers.CharField(
        style={'input_type': 'password'},
        trim_whitespace=False
    )

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        if email and password:
            user = authenticate(request=self.context.get('request'), username=email, password=password)

            if not user:
                msg = 'Invalid email or password'
                raise serializers.ValidationError(msg, code='authentication')
        else:
            msg = 'Must include "email" and "password"'
            raise serializers.ValidationError(msg, code='authentication')

        data['user'] = user
        return data


class AuthTokenSerializer(serializers.Serializer):
    """Serializer for returning auth token"""

    token = serializers.CharField()
    user = UserSerializer()

    class Meta:
        fields = ['token', 'user']
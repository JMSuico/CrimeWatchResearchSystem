"""
CrimeWatch — UserSerializer
Converts User model ↔ JSON.
Validates: email format, password strength, role values.
Password: write_only=True (never in response).
"""
from rest_framework import serializers
from Data.Models.User import User
from Data.Enums.UserRole import UserRole


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=8)

    class Meta:
        model  = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name',
                  'role', 'password', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_role(self, value):
        """Validate that role is a valid UserRole value."""
        if value not in UserRole.values:
            raise serializers.ValidationError(
                f"Invalid role. Must be one of: {list(UserRole.values)}"
            )
        return value

    def validate_email(self, value):
        """Validate email uniqueness on create."""
        if self.instance is None:  # Create
            if User.objects.filter(email=value).exists():
                raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_username(self, value):
        """Validate username uniqueness on create."""
        if self.instance is None:  # Create
            if User.objects.filter(username=value).exists():
                raise serializers.ValidationError("A user with this username already exists.")
        return value


class LoginSerializer(serializers.Serializer):
    """Serializer for login request."""
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)

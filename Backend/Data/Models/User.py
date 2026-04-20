"""
═══════════════════════════════════════════════════════════════
CrimeWatch — User Model
═══════════════════════════════════════════════════════════════
Custom User Model extending AbstractBaseUser + PermissionsMixin.
Fields: username, email, password (hashed), role (UserRole enum),
        is_active, is_staff, created_at, updated_at.

Used by: UserRepository, authentication.py, JWT payload
Role determines: API permissions, dashboard access, visible data
═══════════════════════════════════════════════════════════════
"""
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from Data.Enums.UserRole import UserRole


class UserManager(BaseUserManager):
    """Custom manager for User model."""

    def create_user(self, username, email, password=None, **extra_fields):
        """Create and return a regular user with hashed password."""
        if not username:
            raise ValueError('Username is required.')
        if not email:
            raise ValueError('Email is required.')

        email = self.normalize_email(email)
        extra_fields.setdefault('role', UserRole.OFFICER)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_staff', False)

        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        """Create and return a superuser with ADMIN role."""
        extra_fields.setdefault('role', UserRole.ADMIN)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(username, email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model for CrimeWatch.
    Extends AbstractBaseUser for full control over authentication.
    """
    username   = models.CharField(max_length=150, unique=True)
    email      = models.EmailField(max_length=255, unique=True)
    first_name = models.CharField(max_length=150, blank=True, default='')
    last_name  = models.CharField(max_length=150, blank=True, default='')
    role       = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.OFFICER,
    )
    is_active   = models.BooleanField(default=True)
    is_staff    = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD  = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return f"{self.username} ({self.role})"

    class Meta:
        db_table            = 'users'
        ordering            = ['-created_at']
        verbose_name        = 'User'
        verbose_name_plural = 'Users'

"""
═══════════════════════════════════════════════════════════════
CrimeWatch — UserService Implementation
═══════════════════════════════════════════════════════════════
Implements IUserService.
Handles: password hashing (Django make_password), role assignment,
         user validation before create/update.
Calls: UserRepository (never DB directly)
═══════════════════════════════════════════════════════════════
"""
from Services.Interfaces.IUserService import IUserService
from Repositories.Implementations.UserRepository import UserRepository
from Data.Enums.UserRole import UserRole
from django.contrib.auth.hashers import make_password


class UserService(IUserService):

    def __init__(self):
        self.user_repository = UserRepository()

    def create_user(self, user_data: dict) -> dict:
        """
        Create a new user with hashed password and validated role.
        Raises ValueError for invalid input.
        """
        # Validate role
        role = user_data.get('role', UserRole.OFFICER)
        if role not in UserRole.values:
            raise ValueError(f"Invalid role: {role}. Must be one of: {UserRole.values}")

        # Validate required fields
        if not user_data.get('username'):
            raise ValueError("Username is required.")
        if not user_data.get('email'):
            raise ValueError("Email is required.")
        if not user_data.get('password'):
            raise ValueError("Password is required.")

        # Create user (password hashing handled by UserManager.create_user)
        user = self.user_repository.add(user_data)
        return user

    def update_user(self, user_id: int, user_data: dict) -> dict:
        """Update user fields. Hash password if provided."""
        # Hash password if being updated
        if 'password' in user_data and user_data['password']:
            user_data['password'] = make_password(user_data['password'])

        # Validate role if being updated
        if 'role' in user_data:
            if user_data['role'] not in UserRole.values:
                raise ValueError(f"Invalid role: {user_data['role']}")

        return self.user_repository.update(user_id, user_data)

    def get_user(self, user_id: int):
        """Get a single user by ID."""
        return self.user_repository.get_by_id(user_id)

    def get_users(self):
        """Get all users."""
        return self.user_repository.get_all()

    def delete_user(self, user_id: int):
        """Delete a user by ID."""
        self.user_repository.delete(user_id)

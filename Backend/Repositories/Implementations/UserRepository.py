"""
═══════════════════════════════════════════════════════════════
CrimeWatch — UserRepository Implementation
═══════════════════════════════════════════════════════════════
Implements IUserRepository using Django ORM.
All queries use: User.objects.*
NO business logic — pure data access.

Used by: UserService
═══════════════════════════════════════════════════════════════
"""
from Repositories.Interfaces.IUserRepository import IUserRepository
from Data.Models.User import User


class UserRepository(IUserRepository):

    def get_all(self):
        """Return all users ordered by created_at desc."""
        return User.objects.all()

    def get_by_id(self, user_id: int):
        """Return a user by primary key. Raises User.DoesNotExist if not found."""
        return User.objects.get(id=user_id)

    def get_by_email(self, email: str):
        """Return a user by email. Raises User.DoesNotExist if not found."""
        return User.objects.get(email=email)

    def get_by_username(self, username: str):
        """Return a user by username. Raises User.DoesNotExist if not found."""
        return User.objects.get(username=username)

    def add(self, user_data: dict):
        """Create and return a new user. Password is handled by service layer."""
        return User.objects.create_user(**user_data)

    def update(self, user_id: int, user_data: dict):
        """Update user fields and return the updated user."""
        User.objects.filter(id=user_id).update(**user_data)
        return User.objects.get(id=user_id)

    def delete(self, user_id: int):
        """Delete a user by primary key."""
        User.objects.filter(id=user_id).delete()

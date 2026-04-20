"""
═══════════════════════════════════════════════════════════════
CrimeWatch — IUserRepository Interface
═══════════════════════════════════════════════════════════════
Abstract base class defining user data operations.
Implemented by: Repositories/Implementations/UserRepository.py

Methods: get_all, get_by_id, get_by_email, add, update, delete
Rules:
  ✅ Return QuerySets or model instances — NOT dicts
  ❌ NO business logic in repository methods
  ❌ NO calculations in repository methods
═══════════════════════════════════════════════════════════════
"""
from abc import ABC, abstractmethod


class IUserRepository(ABC):

    @abstractmethod
    def get_all(self):
        """Return all users."""
        pass

    @abstractmethod
    def get_by_id(self, user_id: int):
        """Return a user by primary key."""
        pass

    @abstractmethod
    def get_by_email(self, email: str):
        """Return a user by email address."""
        pass

    @abstractmethod
    def get_by_username(self, username: str):
        """Return a user by username."""
        pass

    @abstractmethod
    def add(self, user_data: dict):
        """Create and return a new user."""
        pass

    @abstractmethod
    def update(self, user_id: int, user_data: dict):
        """Update and return an existing user."""
        pass

    @abstractmethod
    def delete(self, user_id: int):
        """Delete a user by primary key."""
        pass

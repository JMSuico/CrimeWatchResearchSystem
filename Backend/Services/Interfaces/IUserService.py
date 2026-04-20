"""
CrimeWatch — IUserService Interface
Abstract class: create_user, update_user, get_user, get_users, delete_user
"""
from abc import ABC, abstractmethod


class IUserService(ABC):

    @abstractmethod
    def create_user(self, user_data: dict) -> dict:
        pass

    @abstractmethod
    def update_user(self, user_id: int, user_data: dict) -> dict:
        pass

    @abstractmethod
    def get_user(self, user_id: int):
        pass

    @abstractmethod
    def get_users(self):
        pass

    @abstractmethod
    def delete_user(self, user_id: int):
        pass

"""
CrimeWatch — ICrimeService Interface
Abstract class: report_crime, update_crime, get_crimes, get_crime, geocode_address
"""
from abc import ABC, abstractmethod


class ICrimeService(ABC):

    @abstractmethod
    def report_crime(self, crime_data: dict) -> dict:
        pass

    @abstractmethod
    def update_crime(self, crime_id: int, crime_data: dict) -> dict:
        pass

    @abstractmethod
    def get_crimes(self, filters: dict) -> list:
        pass

    @abstractmethod
    def get_crime(self, crime_id: int):
        pass

    @abstractmethod
    def geocode_address(self, address: str):
        pass

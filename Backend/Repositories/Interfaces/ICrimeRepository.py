"""
═══════════════════════════════════════════════════════════════
CrimeWatch — ICrimeRepository Interface
═══════════════════════════════════════════════════════════════
Abstract base class for crime record data operations.
Implemented by: Repositories/Implementations/CrimeRepository.py

Methods: get_all, get_by_id, filter_by_area, filter_by_date,
         filter_by_level, add, update, delete
Rules:
  ✅ Return QuerySets or model instances — NOT dicts
  ❌ NO business logic or calculations
  ❌ NO service calls from repository
═══════════════════════════════════════════════════════════════
"""
from abc import ABC, abstractmethod


class ICrimeRepository(ABC):

    @abstractmethod
    def get_all(self):
        """Return all crime records."""
        pass

    @abstractmethod
    def get_by_id(self, crime_id: int):
        """Return a crime record by primary key."""
        pass

    @abstractmethod
    def filter_by_area(self, area: str):
        """Return crime records for a specific area/barangay."""
        pass

    @abstractmethod
    def filter_by_date(self, start_date, end_date):
        """Return crime records within a date range."""
        pass

    @abstractmethod
    def filter_by_level(self, crime_level: str):
        """Return crime records of a specific CrimeLevel."""
        pass

    @abstractmethod
    def add(self, crime_data: dict):
        """Create and return a new crime record."""
        pass

    @abstractmethod
    def update(self, crime_id: int, crime_data: dict):
        """Update and return an existing crime record."""
        pass

    @abstractmethod
    def delete(self, crime_id: int):
        """Delete a crime record by primary key."""
        pass

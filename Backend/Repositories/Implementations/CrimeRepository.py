"""
═══════════════════════════════════════════════════════════════
CrimeWatch — CrimeRepository Implementation
═══════════════════════════════════════════════════════════════
Implements ICrimeRepository using Django ORM.
Includes filter_by_area() for heatmap data aggregation.
Uses select_related('location') to avoid N+1 queries.

Used by: CrimeService, RiskService
═══════════════════════════════════════════════════════════════
"""
from Repositories.Interfaces.ICrimeRepository import ICrimeRepository
from Data.Models.CrimeRecord import CrimeRecord


class CrimeRepository(ICrimeRepository):

    def get_all(self):
        """Return all crime records with related location data."""
        return CrimeRecord.objects.select_related('location', 'officer').all()

    def get_by_id(self, crime_id: int):
        """Return a crime record by primary key with related data."""
        return CrimeRecord.objects.select_related('location', 'officer').get(id=crime_id)

    def filter_by_area(self, area: str):
        """Return crime records for a specific area/barangay."""
        return CrimeRecord.objects.filter(
            location__barangay=area
        ).select_related('location', 'officer')

    def filter_by_date(self, start_date, end_date):
        """Return crime records within a date range."""
        return CrimeRecord.objects.filter(
            date_time__range=(start_date, end_date)
        ).select_related('location', 'officer')

    def filter_by_level(self, crime_level: str):
        """Return crime records of a specific CrimeLevel."""
        return CrimeRecord.objects.filter(
            crime_level=crime_level
        ).select_related('location', 'officer')

    def add(self, crime_data: dict):
        """Create and return a new crime record."""
        return CrimeRecord.objects.create(**crime_data)

    def update(self, crime_id: int, crime_data: dict):
        """Update and return an existing crime record."""
        CrimeRecord.objects.filter(id=crime_id).update(**crime_data)
        return CrimeRecord.objects.select_related('location', 'officer').get(id=crime_id)

    def delete(self, crime_id: int):
        """Delete a crime record by primary key."""
        CrimeRecord.objects.filter(id=crime_id).delete()

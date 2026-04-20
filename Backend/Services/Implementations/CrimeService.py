"""
═══════════════════════════════════════════════════════════════
CrimeWatch — CrimeService Implementation
═══════════════════════════════════════════════════════════════
Implements ICrimeService.
Pipeline Steps 1-3:
  1. Validate crime record input
  2. Call geocoding (geopy) → create Location
  3. Assign CrimeLevel + severity weight → save
  4. Trigger RiskService.compute_risk_scores(area)

Calls: CrimeRepository, RiskService (never DB directly)
═══════════════════════════════════════════════════════════════
"""
from Services.Interfaces.ICrimeService import ICrimeService
from Repositories.Implementations.CrimeRepository import CrimeRepository
from Data.Models.Location import Location
from Data.Enums.CrimeLevel import CrimeLevel
from geopy.geocoders import Nominatim


class CrimeService(ICrimeService):

    def __init__(self):
        self.crime_repository = CrimeRepository()
        self.geocoder = Nominatim(user_agent='crimewatch')
        # RiskService imported lazily to avoid circular imports
        self._risk_service = None

    @property
    def risk_service(self):
        """Lazy import to avoid circular dependency."""
        if self._risk_service is None:
            from Services.Implementations.RiskService import RiskService
            self._risk_service = RiskService()
        return self._risk_service

    def report_crime(self, crime_data: dict) -> dict:
        """
        Full encoding pipeline:
        Step 1: Validate crime level
        Step 2: Geocode address → create Location
        Step 3: Save crime record
        Step 4: Trigger risk recomputation
        """
        # Step 1: Validate crime level
        crime_level = crime_data.get('crime_level')
        if crime_level not in CrimeLevel.values:
            raise ValueError(f"Invalid crime level: {crime_level}. Must be one of: {CrimeLevel.values}")

        # Step 2: Geocode address (Pipeline Step 2)
        address = crime_data.pop('address', None)
        if address:
            location = self.geocode_address(address)
            crime_data['location'] = location
        elif 'location' not in crime_data:
            raise ValueError("Either 'address' or 'location' must be provided.")

        # Step 3: Save crime record (Pipeline Step 1 complete)
        crime_record = self.crime_repository.add(crime_data)

        # Step 4: Trigger risk recomputation (Pipeline Step 4)
        area = crime_record.location.barangay if crime_record.location else None
        if area:
            self.risk_service.compute_risk_scores(area=area)

        return crime_record

    def update_crime(self, crime_id: int, crime_data: dict) -> dict:
        """Update an existing crime record."""
        # Validate crime level if being updated
        if 'crime_level' in crime_data:
            if crime_data['crime_level'] not in CrimeLevel.values:
                raise ValueError(f"Invalid crime level: {crime_data['crime_level']}")

        return self.crime_repository.update(crime_id, crime_data)

    def get_crimes(self, filters: dict) -> list:
        """Get crime records with optional filters."""
        if filters.get('area'):
            return list(self.crime_repository.filter_by_area(filters['area']))
        if filters.get('crime_level'):
            return list(self.crime_repository.filter_by_level(filters['crime_level']))
        if filters.get('start_date') and filters.get('end_date'):
            return list(self.crime_repository.filter_by_date(
                filters['start_date'], filters['end_date']
            ))
        return list(self.crime_repository.get_all())

    def get_crime(self, crime_id: int):
        """Get a single crime record by ID."""
        return self.crime_repository.get_by_id(crime_id)

    def geocode_address(self, address: str) -> 'Location':
        """
        Pipeline Step 2: Convert address string to coordinates via geopy.
        Creates and returns a Location model instance.
        """
        geo_result = self.geocoder.geocode(address)
        if not geo_result:
            raise ValueError(f"Could not geocode address: {address}")

        # Extract barangay from address (Philippine format)
        barangay = self._extract_barangay(address)

        return Location.objects.create(
            address=address,
            latitude=geo_result.latitude,
            longitude=geo_result.longitude,
            barangay=barangay,
        )

    def _extract_barangay(self, address: str) -> str:
        """
        Extract barangay name from Philippine address format.
        Simple extraction — looks for 'Brgy.' or 'Barangay' prefix.
        """
        address_lower = address.lower()
        for prefix in ['brgy.', 'barangay', 'brgy']:
            if prefix in address_lower:
                idx = address_lower.index(prefix) + len(prefix)
                remainder = address[idx:].strip()
                # Take up to the next comma
                if ',' in remainder:
                    return remainder[:remainder.index(',')].strip()
                return remainder.strip()
        # Fallback: return first part of address
        parts = address.split(',')
        return parts[0].strip() if parts else address.strip()

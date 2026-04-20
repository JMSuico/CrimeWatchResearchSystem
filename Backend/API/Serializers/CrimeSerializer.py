"""
CrimeWatch — CrimeSerializer
Converts CrimeRecord model ↔ JSON.
Nested: LocationSerializer for lat/lng data.
address: write_only=True (triggers geocoding in service).
Validates: CrimeLevel enum, date not in future, required fields.
"""
from rest_framework import serializers
from Data.Models.CrimeRecord import CrimeRecord
from Data.Models.Location import Location
from Data.Enums.CrimeLevel import CrimeLevel
from django.utils import timezone


class LocationSerializer(serializers.ModelSerializer):
    """Serializer for Location model — read only in crime responses."""
    class Meta:
        model  = Location
        fields = ['id', 'address', 'latitude', 'longitude', 'barangay']


class CrimeSerializer(serializers.ModelSerializer):
    """Serializer for CrimeRecord — handles encoding pipeline input/output."""
    location = LocationSerializer(read_only=True)
    address  = serializers.CharField(write_only=True, required=False)

    class Meta:
        model  = CrimeRecord
        fields = ['id', 'crime_type', 'crime_level', 'date_time',
                  'location', 'address', 'officer', 'status',
                  'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'location']

    def validate_crime_level(self, value):
        """Validate that crime_level is a valid CrimeLevel enum value."""
        if value not in CrimeLevel.values:
            raise serializers.ValidationError(
                f"Invalid crime level. Must be one of: {list(CrimeLevel.values)}"
            )
        return value

    def validate_date_time(self, value):
        """Validate that date/time is not in the future."""
        if value > timezone.now():
            raise serializers.ValidationError("Date/time cannot be in the future.")
        return value

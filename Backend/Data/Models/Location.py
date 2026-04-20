"""
═══════════════════════════════════════════════════════════════
CrimeWatch — Location Model
═══════════════════════════════════════════════════════════════
Geographic coordinate model for crime incidents.
Fields: address, latitude, longitude, barangay, created_at.

Created by: CrimeService.geocode_address() via geopy Nominatim
Used by: heatmap generation, spatial analysis, map markers
═══════════════════════════════════════════════════════════════
"""
from django.db import models


class Location(models.Model):
    """Geographic coordinates for a crime incident location."""

    address    = models.CharField(max_length=500)
    latitude   = models.DecimalField(max_digits=9, decimal_places=6)
    longitude  = models.DecimalField(max_digits=9, decimal_places=6)
    barangay   = models.CharField(max_length=255, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.address} ({self.latitude}, {self.longitude})"

    class Meta:
        db_table            = 'locations'
        ordering            = ['-created_at']
        verbose_name        = 'Location'
        verbose_name_plural = 'Locations'

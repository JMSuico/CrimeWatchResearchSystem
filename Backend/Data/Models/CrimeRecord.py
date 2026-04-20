"""
═══════════════════════════════════════════════════════════════
CrimeWatch — CrimeRecord Model
═══════════════════════════════════════════════════════════════
Main crime data entity.
Fields: crime_type, crime_level (CrimeLevel enum), date_time,
        location (FK→Location), officer (FK→User), status,
        description, created_at, updated_at.

Status: OPEN | CLOSED | UNDER_INVESTIGATION
Used by: CrimeRepository, CrimeService, CrimeSerializer

Pipeline Steps 1-3:
  Step 1: Incident Encoding → CrimeView.create()
  Step 2: Geocoding → CrimeService.geocode_address() → Location FK
  Step 3: Classification → crime_level validated via CrimeLevel enum
═══════════════════════════════════════════════════════════════
"""
from django.db import models
from Data.Enums.CrimeLevel import CrimeLevel


class CrimeRecordStatus(models.TextChoices):
    """Status choices for a crime record."""
    OPEN                 = 'OPEN',                 'Open'
    CLOSED               = 'CLOSED',               'Closed'
    UNDER_INVESTIGATION  = 'UNDER_INVESTIGATION',  'Under Investigation'


class CrimeRecord(models.Model):
    """Main crime incident record."""

    crime_type   = models.CharField(max_length=255)
    crime_level  = models.CharField(
        max_length=20,
        choices=CrimeLevel.choices,
    )
    date_time    = models.DateTimeField()
    location     = models.ForeignKey(
        'Data.Location',
        on_delete=models.CASCADE,
        related_name='crime_records',
    )
    officer      = models.ForeignKey(
        'Data.User',
        on_delete=models.CASCADE,
        related_name='encoded_crimes',
    )
    status       = models.CharField(
        max_length=25,
        choices=CrimeRecordStatus.choices,
        default=CrimeRecordStatus.OPEN,
    )
    description  = models.TextField(blank=True, default='')
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.crime_type} - {self.crime_level} ({self.date_time.strftime('%Y-%m-%d')})"

    class Meta:
        db_table            = 'crime_records'
        ordering            = ['-date_time']
        verbose_name        = 'Crime Record'
        verbose_name_plural = 'Crime Records'

"""
═══════════════════════════════════════════════════════════════
CrimeWatch — RiskScore Model
═══════════════════════════════════════════════════════════════
Computed risk score per area (barangay).
Fields: area (unique), score (0-100), classification (RED|YELLOW|GREEN),
        centroid_lat, centroid_lng, computed_at.

Populated by: RiskService.compute_risk_scores()
Read by: RiskView.get_heatmap_data(), heatmap endpoint

Classification thresholds (SACRED — must match frontend):
  score ≥ 70 → RED (HIGH)
  40 ≤ score < 70 → YELLOW (MODERATE)
  score < 40 → GREEN (LOW)
═══════════════════════════════════════════════════════════════
"""
from django.db import models


class RiskClassification(models.TextChoices):
    """Risk classification levels."""
    RED    = 'RED',    'High Risk'
    YELLOW = 'YELLOW', 'Moderate Risk'
    GREEN  = 'GREEN',  'Low Risk'


class RiskScore(models.Model):
    """Computed risk score for a specific area (barangay)."""

    area            = models.CharField(max_length=255, unique=True)
    score           = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    classification  = models.CharField(
        max_length=10,
        choices=RiskClassification.choices,
        default=RiskClassification.GREEN,
    )
    centroid_lat    = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    centroid_lng    = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    computed_at     = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.area}: {self.score} ({self.classification})"

    class Meta:
        db_table            = 'risk_scores'
        ordering            = ['-score']
        verbose_name        = 'Risk Score'
        verbose_name_plural = 'Risk Scores'

"""
═══════════════════════════════════════════════════════════════
CrimeWatch — CrimeLevel Enumeration
═══════════════════════════════════════════════════════════════
Django TextChoices for crime severity classification.

LEVEL_1 = 'GRAVE'         → severity weight 4 (homicide, murder)
LEVEL_2 = 'LESS_GRAVE'    → severity weight 3 (serious physical injury)
LEVEL_3 = 'LIGHT'         → severity weight 2 (slight physical injury)
LEVEL_4 = 'SPECIAL_LAWS'  → severity weight 1 (illegal drugs, VAWC)

Weights used by RiskService for risk score computation:
  risk_score = Σ(frequency_i × weight_i) / max_possible × 100

⚠️  Frontend must mirror this exactly in:
    - lib/types/crime.ts → CrimeLevel enum
    - styles/colors/crime-level.ts → level weights and colors
⚠️  NEVER change existing enum values after migration — breaks data
⚠️  Only ADD new values — never rename or remove
═══════════════════════════════════════════════════════════════
"""
from django.db import models


class CrimeLevel(models.TextChoices):
    LEVEL_1 = 'GRAVE',        'Level 1 - Grave Felony'
    LEVEL_2 = 'LESS_GRAVE',   'Level 2 - Less Grave Felony'
    LEVEL_3 = 'LIGHT',        'Level 3 - Light Felony'
    LEVEL_4 = 'SPECIAL_LAWS', 'Level 4 - Special Laws'

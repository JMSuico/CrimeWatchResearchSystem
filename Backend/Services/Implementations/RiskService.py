"""
═══════════════════════════════════════════════════════════════
CrimeWatch — RiskService Implementation
═══════════════════════════════════════════════════════════════
CORE SYSTEM LOGIC — crime prediction engine.

Pipeline Steps 4-6:
  Step 4: compute_risk_scores(area)
    → Σ(frequency × weight) / max_possible × 100
    → classify: ≥70=RED, 40-69=YELLOW, <40=GREEN
  Step 5: get_heatmap_data()
    → return [{area, lat, lng, score, classification}]
  Step 6: run_predictions(time_window)
    → scikit-learn KNN + Random Forest hotspot forecasting

Severity weights (SACRED — matches frontend crime-level.ts):
  GRAVE=4, LESS_GRAVE=3, LIGHT=2, SPECIAL_LAWS=1

Risk thresholds (SACRED — matches frontend risk.ts):
  HIGH ≥ 70 → RED | MODERATE 40-69 → YELLOW | LOW < 40 → GREEN
═══════════════════════════════════════════════════════════════
"""
from Services.Interfaces.IRiskService import IRiskService
from Repositories.Implementations.CrimeRepository import CrimeRepository
from Data.Models.RiskScore import RiskScore
from Data.Enums.CrimeLevel import CrimeLevel
from django.conf import settings

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier


class RiskService(IRiskService):

    # Severity weights — MUST match frontend crime-level.ts AND styles/colors/crime-level.ts
    SEVERITY_WEIGHTS = {
        CrimeLevel.LEVEL_1: 4,  # GRAVE
        CrimeLevel.LEVEL_2: 3,  # LESS_GRAVE
        CrimeLevel.LEVEL_3: 2,  # LIGHT
        CrimeLevel.LEVEL_4: 1,  # SPECIAL_LAWS
    }

    def __init__(self):
        self.crime_repository   = CrimeRepository()
        self.HIGH_THRESHOLD     = getattr(settings, 'RISK_HIGH_THRESHOLD', 70)
        self.MODERATE_THRESHOLD = getattr(settings, 'RISK_MODERATE_THRESHOLD', 40)

    # ─── Pipeline Step 4: Risk Score Computation ───────────────────────
    def compute_risk_scores(self, area: str = None):
        """
        Compute risk score for one area or all areas.
        Formula: Σ(frequency_i × weight_i) / max_possible × 100
        Thresholds: ≥70=RED | 40-69=YELLOW | <40=GREEN
        MUST match frontend styles/colors/risk.ts thresholds.
        """
        areas = [area] if area else self._get_all_areas()

        for current_area in areas:
            crimes = self.crime_repository.filter_by_area(current_area)

            if not crimes.exists():
                continue

            # Count crimes by level
            level_counts = {}
            centroid_lat_sum = 0
            centroid_lng_sum = 0
            count = 0

            for crime in crimes:
                lvl = crime.crime_level
                level_counts[lvl] = level_counts.get(lvl, 0) + 1
                if crime.location:
                    centroid_lat_sum += float(crime.location.latitude)
                    centroid_lng_sum += float(crime.location.longitude)
                    count += 1

            # Compute weighted sum
            weighted_sum = sum(
                cnt * self.SEVERITY_WEIGHTS.get(lvl, 1)
                for lvl, cnt in level_counts.items()
            )

            # Normalize to 0-100 scale
            total_crimes = sum(level_counts.values())
            max_possible = max(total_crimes * 4, 1)  # Max weight is 4
            score = min((weighted_sum / max_possible) * 100, 100)

            # Classify
            classification = self._classify(score)

            # Compute centroid
            centroid_lat = centroid_lat_sum / count if count > 0 else None
            centroid_lng = centroid_lng_sum / count if count > 0 else None

            # Save or update
            RiskScore.objects.update_or_create(
                area=current_area,
                defaults={
                    'score': round(score, 2),
                    'classification': classification,
                    'centroid_lat': round(centroid_lat, 6) if centroid_lat else None,
                    'centroid_lng': round(centroid_lng, 6) if centroid_lng else None,
                }
            )

    def _classify(self, score: float) -> str:
        """MUST match frontend styles/colors/risk.ts thresholds."""
        if score >= self.HIGH_THRESHOLD:
            return 'RED'
        elif score >= self.MODERATE_THRESHOLD:
            return 'YELLOW'
        else:
            return 'GREEN'

    # ─── Pipeline Step 5: Heatmap Data Output ──────────────────────────
    def get_heatmap_data(self) -> list:
        """Return all risk scores with coordinates for heatmap rendering."""
        risk_scores = RiskScore.objects.all()
        return [
            {
                'area':           rs.area,
                'latitude':       float(rs.centroid_lat) if rs.centroid_lat else None,
                'longitude':      float(rs.centroid_lng) if rs.centroid_lng else None,
                'score':          float(rs.score),
                'classification': rs.classification,
                'computed_at':    rs.computed_at.isoformat() if rs.computed_at else None,
            }
            for rs in risk_scores
        ]

    # ─── Pipeline Step 6: Hotspot Prediction ───────────────────────────
    def run_predictions(self, time_window_days: int = 7) -> list:
        """Train and run crime hotspot prediction model via scikit-learn."""
        crimes = list(self.crime_repository.get_all())
        if len(crimes) < 10:
            return []  # Insufficient data for prediction

        df = pd.DataFrame([{
            'latitude':        float(c.location.latitude) if c.location else 0,
            'longitude':       float(c.location.longitude) if c.location else 0,
            'hour':            c.date_time.hour,
            'day_of_week':     c.date_time.weekday(),
            'month':           c.date_time.month,
            'severity_weight': self.SEVERITY_WEIGHTS.get(c.crime_level, 1),
            'area':            c.location.barangay if c.location else 'Unknown',
        } for c in crimes])

        features = ['latitude', 'longitude', 'hour', 'day_of_week',
                     'month', 'severity_weight']
        X = df[features].values

        # Create risk labels for training
        area_scores = {}
        for _, row in df.iterrows():
            area = row['area']
            weight = row['severity_weight']
            area_scores[area] = area_scores.get(area, 0) + weight

        # Normalize area scores and classify
        if area_scores:
            max_score = max(area_scores.values())
            labels = []
            for _, row in df.iterrows():
                area = row['area']
                normalized = (area_scores.get(area, 0) / max(max_score, 1)) * 100
                labels.append(self._classify(normalized))
            y = np.array(labels)
        else:
            return []

        # Train Random Forest (primary model)
        try:
            rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
            rf_model.fit(X, y)

            # Generate predictions for unique areas
            predictions = []
            for area in df['area'].unique():
                area_data = df[df['area'] == area]
                if len(area_data) == 0:
                    continue

                avg_features = area_data[features].mean().values.reshape(1, -1)
                predicted_level = rf_model.predict(avg_features)[0]
                confidence_scores = rf_model.predict_proba(avg_features)[0]
                max_confidence = float(max(confidence_scores)) * 100

                predictions.append({
                    'area': area,
                    'predicted_level': predicted_level,
                    'confidence': round(max_confidence, 1),
                    'time_window': f'{time_window_days} days',
                    'crime_count': len(area_data),
                })

            return sorted(predictions, key=lambda x: x['confidence'], reverse=True)

        except Exception:
            return []

    # ─── Temporal Pattern Detection ────────────────────────────────────
    def detect_temporal_patterns(self) -> dict:
        """Analyze peak hours, day-of-week, seasonal trends (feeds analytics endpoints)."""
        crimes = list(self.crime_repository.get_all())
        if not crimes:
            return {'peak_hours': {}, 'peak_days': {}, 'seasonal': {}}

        df = pd.DataFrame([{
            'hour':        c.date_time.hour,
            'day_of_week': c.date_time.weekday(),
            'month':       c.date_time.month,
        } for c in crimes])

        return {
            'peak_hours': df['hour'].value_counts().to_dict(),
            'peak_days':  df['day_of_week'].value_counts().to_dict(),
            'seasonal':   df['month'].value_counts().to_dict(),
        }

    def _get_all_areas(self) -> list:
        """Get all unique area names from RiskScore records."""
        return list(RiskScore.objects.values_list('area', flat=True).distinct())

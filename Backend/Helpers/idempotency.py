"""
═══════════════════════════════════════════════════════════════
CrimeWatch — Idempotency Mixin
═══════════════════════════════════════════════════════════════
IdempotencyMixin — applied to POST ViewSets/APIViews.
check_idempotency_key(key) → cached response | None
store_idempotency_key(key, response, status) → void

Applied to: CrimeView (create), UserView (create),
            ReportView (generate), RiskView (predictions/run)
Uses: IdempotencyKey model

Behavior:
  - Key exists + not expired → return stored response (HTTP 409)
  - Key missing → return 400 Bad Request
  - Key new → process normally
  - Key expired (>24h) → treat as new
═══════════════════════════════════════════════════════════════
"""
from Data.Models.IdempotencyKey import IdempotencyKey
from django.utils import timezone
from datetime import timedelta
from decouple import config


class IdempotencyMixin:
    """Mixin for POST views to prevent duplicate request processing."""

    EXPIRY_HOURS = config('IDEMPOTENCY_KEY_EXPIRY_HOURS', default=24, cast=int)

    def check_idempotency_key(self, key: str) -> dict | None:
        """
        Check if idempotency key exists and is not expired.
        Returns: cached response dict if exists, None otherwise.
        """
        if not key:
            return None

        try:
            record = IdempotencyKey.objects.get(
                key=key,
                expires_at__gt=timezone.now()
            )
            return {
                'response': record.response_body,
                'status_code': record.status_code,
            }
        except IdempotencyKey.DoesNotExist:
            return None

    def store_idempotency_key(self, key: str, response_data: dict, status_code: int) -> None:
        """
        Store idempotency key with response for future duplicate detection.
        Key expires after EXPIRY_HOURS (default: 24 hours).
        """
        if not key:
            return

        IdempotencyKey.objects.update_or_create(
            key=key,
            defaults={
                'response_body': response_data,
                'status_code':   status_code,
                'endpoint':      '',  # Set by view if needed
                'expires_at':    timezone.now() + timedelta(hours=self.EXPIRY_HOURS),
            }
        )

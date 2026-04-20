"""
═══════════════════════════════════════════════════════════════
CrimeWatch — IdempotencyKey Model
═══════════════════════════════════════════════════════════════
Stores idempotency keys for POST endpoint deduplication.
Fields: key (UUID, unique), response_body (JSON), status_code (int),
        endpoint (str), created_at, expires_at (24h TTL).

Used by: IdempotencyMixin (Helpers/idempotency.py)
Cleaned by: clean_idempotency_keys management command

Behavior:
  - Client sends POST with Idempotency-Key header
  - Server checks if key exists and not expired
  - IF EXISTS → return stored response (no duplicate created)
  - IF NEW → process, store key + response, return response
  - Key expires after 24 hours (IDEMPOTENCY_KEY_EXPIRY_HOURS)
═══════════════════════════════════════════════════════════════
"""
from django.db import models
import uuid


class IdempotencyKey(models.Model):
    """Idempotency key storage for POST endpoint deduplication."""

    key            = models.UUIDField(unique=True, default=uuid.uuid4)
    response_body  = models.JSONField(default=dict)
    status_code    = models.IntegerField(default=200)
    endpoint       = models.CharField(max_length=500, blank=True, default='')
    created_at     = models.DateTimeField(auto_now_add=True)
    expires_at     = models.DateTimeField()

    def __str__(self):
        return f"Key: {self.key} | Endpoint: {self.endpoint} | Status: {self.status_code}"

    class Meta:
        db_table            = 'idempotency_keys'
        ordering            = ['-created_at']
        verbose_name        = 'Idempotency Key'
        verbose_name_plural = 'Idempotency Keys'

"""
CrimeWatch — clean_idempotency_keys command
Deletes expired IdempotencyKey records (older than 24h).
Run via: cron job or periodic task in production.
Usage: python manage.py clean_idempotency_keys
"""
from django.core.management.base import BaseCommand
from Data.Models.IdempotencyKey import IdempotencyKey
from django.utils import timezone


class Command(BaseCommand):
    help = 'Delete expired idempotency keys (older than 24 hours)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('\n  ═══ CrimeWatch — Cleaning Expired Idempotency Keys ═══\n'))

        expired = IdempotencyKey.objects.filter(expires_at__lt=timezone.now())
        count = expired.count()
        expired.delete()

        self.stdout.write(self.style.SUCCESS(
            f'\n  ✅ Deleted {count} expired idempotency key(s).\n'
        ))

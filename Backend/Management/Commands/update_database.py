"""
CrimeWatch — update_database command
Equivalent to: Django migrate
Mirrors .NET EF Core: Update-Database
Usage: python manage.py update_database
"""
from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Apply all pending migrations (equivalent to migrate)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('\n  ═══ CrimeWatch — Applying Migrations ═══\n'))
        call_command('migrate')
        self.stdout.write(self.style.SUCCESS('\n  ✅ Database updated successfully.\n'))

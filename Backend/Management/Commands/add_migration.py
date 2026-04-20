"""
CrimeWatch — add_migration command
Equivalent to: Django makemigrations
Mirrors .NET EF Core: Add-Migration <name>
Usage: python manage.py add_migration <migration_name>
"""
from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Create a new migration (equivalent to makemigrations)'

    def add_arguments(self, parser):
        parser.add_argument('name', nargs='?', default=None, help='Migration name')

    def handle(self, *args, **options):
        name = options.get('name')
        self.stdout.write(self.style.NOTICE('\n  ═══ CrimeWatch — Creating Migration ═══\n'))

        kwargs = {}
        if name:
            kwargs['name'] = name
            self.stdout.write(f"  Migration name: {name}")

        call_command('makemigrations', 'Backend', **kwargs)
        self.stdout.write(self.style.SUCCESS('\n  ✅ Migration created successfully.\n'))

"""
CrimeWatch — createsuperuser_custom command
Default mode: creates admin with preset credentials (for dev)
Interactive mode: prompts for username, email, password
Sets role: ADMIN automatically
Usage: python manage.py createsuperuser_custom
       python manage.py createsuperuser_custom --interactive
"""
from django.core.management.base import BaseCommand
from Data.Models.User import User
from Data.Enums.UserRole import UserRole


class Command(BaseCommand):
    help = 'Create a CrimeWatch admin user (default or interactive mode)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--interactive', action='store_true',
            help='Prompt for username, email, and password'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('\n  ═══ CrimeWatch — Create Admin User ═══\n'))

        if options['interactive']:
            username = input('  Username: ').strip()
            email    = input('  Email: ').strip()
            password = input('  Password: ').strip()
        else:
            # Default dev credentials
            username = 'admin'
            email    = 'admin@crimewatch.local'
            password = 'admin123!'
            self.stdout.write('  Using default dev credentials:')
            self.stdout.write(f'    Username: {username}')
            self.stdout.write(f'    Email:    {email}')
            self.stdout.write(f'    Password: {password}')

        if not username or not email or not password:
            self.stdout.write(self.style.ERROR('\n  ❌ All fields are required.\n'))
            return

        # Check if user already exists
        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f'\n  ⚠  User "{username}" already exists.\n'))
            return

        # Create superuser with ADMIN role
        user = User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
            role=UserRole.ADMIN,
        )

        self.stdout.write(self.style.SUCCESS(
            f'\n  ✅ Admin user "{user.username}" created successfully.'
            f'\n     Role: {user.role}'
            f'\n     Email: {user.email}\n'
        ))

"""CrimeWatch Backend App Configuration."""
from django.apps import AppConfig


class BackendConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Backend'
    verbose_name = 'CrimeWatch Backend'

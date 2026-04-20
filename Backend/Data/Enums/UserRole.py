"""
═══════════════════════════════════════════════════════════════
CrimeWatch — UserRole Enumeration
═══════════════════════════════════════════════════════════════
Django TextChoices enumeration for user roles.

ADMIN   = full system access (user management, settings, audit logs)
OFFICER = limited access (report, view, encode incidents)

⚠️  Frontend must mirror this exactly in:
    - lib/types/auth.ts → UserRole enum
    - features/auth/types.ts → UserRole
═══════════════════════════════════════════════════════════════
"""
from django.db import models


class UserRole(models.TextChoices):
    ADMIN   = 'ADMIN',   'Administrator'
    OFFICER = 'OFFICER', 'Police Officer'

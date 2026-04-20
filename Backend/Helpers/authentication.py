"""
═══════════════════════════════════════════════════════════════
CrimeWatch — Authentication Helper
═══════════════════════════════════════════════════════════════
Login validation, JWT token generation/verification.
generate_tokens(user) → {access, refresh, role}
verify_credentials(username, password) → User | None

Called by: UserView login endpoint, permissions.py
Token generation uses djangorestframework-simplejwt.
═══════════════════════════════════════════════════════════════
"""
from rest_framework_simplejwt.tokens import RefreshToken
from Data.Models.User import User


def generate_tokens(user: User) -> dict:
    """
    Generate JWT access and refresh tokens for a user.
    Includes role and username in the token payload.
    """
    refresh = RefreshToken.for_user(user)
    # Add custom claims to token payload
    refresh['role']     = user.role
    refresh['username'] = user.username
    refresh['email']    = user.email

    return {
        'access':   str(refresh.access_token),
        'refresh':  str(refresh),
        'role':     user.role,
        'username': user.username,
    }


def verify_credentials(username: str, password: str):
    """
    Validate login credentials.
    Returns: User instance if valid, None otherwise.
    """
    try:
        user = User.objects.get(username=username)
        if user.check_password(password) and user.is_active:
            return user
        return None
    except User.DoesNotExist:
        return None

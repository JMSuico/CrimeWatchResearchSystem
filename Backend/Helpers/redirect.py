"""
═══════════════════════════════════════════════════════════════
CrimeWatch — Redirect Helper
═══════════════════════════════════════════════════════════════
Post-login redirect logic based on user role.
ADMIN   → API documentation for testing
OFFICER → standard success response
═══════════════════════════════════════════════════════════════
"""
from Data.Enums.UserRole import UserRole


def get_login_redirect_url(user_role: str) -> str:
    """
    Return the appropriate redirect URL based on user role.
    ADMIN gets redirected to API docs for testing.
    OFFICER gets standard dashboard.
    """
    if user_role == UserRole.ADMIN:
        return '/api/scalar/v1'
    return '/dashboard/overview'


def get_login_success_response(user_role: str) -> dict:
    """
    Build login success response with redirect info.
    """
    return {
        'redirect_url': get_login_redirect_url(user_role),
        'role': user_role,
    }

"""
═══════════════════════════════════════════════════════════════════════
CrimeWatch — Django Settings
═══════════════════════════════════════════════════════════════════════
Main Django configuration — acts like Program.cs + DI container.
Configures: INSTALLED_APPS, DATABASES (from AppDbContext), REST_FRAMEWORK,
            SPECTACULAR, CORS, SIMPLE_JWT, risk thresholds, auth model.
═══════════════════════════════════════════════════════════════════════
"""
import os
from pathlib import Path
from datetime import timedelta
from decouple import config

# ─── Base Directory ──────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent

# ─── Security ────────────────────────────────────────────────────────
SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-me-in-production')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1').split(',')

# ─── Installed Apps ──────────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party
    'rest_framework',
    'rest_framework_simplejwt',
    'rest_framework_simplejwt.token_blacklist',
    'drf_spectacular',
    'corsheaders',

    # CrimeWatch app
    'Backend',
]

# ─── Middleware ───────────────────────────────────────────────────────
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'urls'

# ─── Templates ───────────────────────────────────────────────────────
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'wsgi.application'

# ─── Database ────────────────────────────────────────────────────────
# Loaded from Data/AppDbContext.py which reads .env
from Data.AppDbContext import get_database_config
DATABASES = get_database_config()

# ─── Custom User Model ──────────────────────────────────────────────
AUTH_USER_MODEL = 'Backend.User'

# ─── Password Validation ────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ─── Internationalization ───────────────────────────────────────────
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Manila'  # Philippine timezone
USE_I18N = True
USE_TZ = True

# ─── Static Files ───────────────────────────────────────────────────
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# ─── Default Primary Key ────────────────────────────────────────────
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ─── CORS Configuration ─────────────────────────────────────────────
CORS_ALLOWED_ORIGINS = config(
    'CORS_ALLOWED_ORIGINS',
    default='http://localhost:3000'
).split(',')
CORS_ALLOW_CREDENTIALS = True

# ─── Django REST Framework ───────────────────────────────────────────
REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '20/hour',
        'user': '1000/day',
    },
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 25,
}

# ─── drf-spectacular (OpenAPI 3 / Scalar V1) ────────────────────────
SPECTACULAR_SETTINGS = {
    'TITLE': 'CrimeWatch API',
    'DESCRIPTION': 'Smart Crime Prediction & Reporting System — Thesis-driven API for Philippine municipal police stations.',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    'COMPONENT_SPLIT_REQUEST': True,
}

# ─── Simple JWT ──────────────────────────────────────────────────────
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(
        minutes=config('JWT_ACCESS_TOKEN_LIFETIME', default=60, cast=int)
    ),
    'REFRESH_TOKEN_LIFETIME': timedelta(
        minutes=config('JWT_REFRESH_TOKEN_LIFETIME', default=1440, cast=int)
    ),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# ─── Risk Thresholds (SACRED — must match frontend) ─────────────────
# ⚠️  These values MUST match frontend styles/colors/risk.ts
RISK_HIGH_THRESHOLD     = config('RISK_HIGH_THRESHOLD', default=70, cast=int)
RISK_MODERATE_THRESHOLD = config('RISK_MODERATE_THRESHOLD', default=40, cast=int)

# ─── Geocoding ───────────────────────────────────────────────────────
GEOCODING_API_KEY = config('GEOCODING_API_KEY', default='')

# ─── Idempotency ─────────────────────────────────────────────────────
IDEMPOTENCY_KEY_EXPIRY_HOURS = config('IDEMPOTENCY_KEY_EXPIRY_HOURS', default=24, cast=int)

# ─── Migration Module ───────────────────────────────────────────────
MIGRATION_MODULES = {
    'Backend': 'Migrations',
}

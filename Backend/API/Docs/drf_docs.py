"""
CrimeWatch — DRF Browsable API Config
URL: http://localhost:8000/api/django/rest/api
Built-in DRF — enabled by BrowsableAPIRenderer in settings.py
"""

DRF_DOCS_CONFIG = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ]
}

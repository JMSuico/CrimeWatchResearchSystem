"""
═══════════════════════════════════════════════════════════════
CrimeWatch — URL Configuration
═══════════════════════════════════════════════════════════════
API URL routing with Scalar V1 and DRF Browsable API.
All endpoints documented via drf-spectacular OpenAPI schema.
═══════════════════════════════════════════════════════════════
"""
from django.contrib import admin
from django.urls import path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

# ─── Import Views ────────────────────────────────────────────────────
from API.Views.UserView import (
    UserListCreateView,
    UserDetailView,
    LoginView,
    LogoutView,
    CurrentUserView,
)
from API.Views.CrimeView import (
    CrimeListCreateView,
    CrimeDetailView,
)
from API.Views.RiskView import (
    RiskScoreListView,
    RiskScoreDetailView,
    HeatmapView,
    PredictionListView,
    PredictionRunView,
    TemporalPatternsView,
)


urlpatterns = [
    # ─── Django Admin ────────────────────────────────────────────────
    path('admin/', admin.site.urls),

    # ─── API Documentation Tools ────────────────────────────────────
    # OpenAPI schema endpoint (used by Scalar V1 and Swagger)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Scalar V1 — Modern API documentation UI
    # Access: http://localhost:8000/api/scalar/v1
    path('api/scalar/v1', SpectacularSwaggerView.as_view(
        url_name='schema'
    ), name='scalar-v1'),

    # DRF Browsable API — accessible via individual endpoint URLs
    # Access: http://localhost:8000/api/django/rest/api
    # (DRF browsable renderer is enabled in settings.py)

    # ─── Authentication ─────────────────────────────────────────────
    path('api/auth/login',     LoginView.as_view(),       name='auth-login'),
    path('api/auth/logout',    LogoutView.as_view(),      name='auth-logout'),
    path('api/auth/me',        CurrentUserView.as_view(), name='auth-me'),

    # ─── Users (ADMIN only) ─────────────────────────────────────────
    path('api/users/',             UserListCreateView.as_view(), name='user-list-create'),
    path('api/users/<int:user_id>/', UserDetailView.as_view(),   name='user-detail'),

    # ─── Crime Records ──────────────────────────────────────────────
    path('api/crime-records/',                CrimeListCreateView.as_view(), name='crime-list-create'),
    path('api/crime-records/<int:crime_id>/', CrimeDetailView.as_view(),     name='crime-detail'),

    # ─── Risk Scores + Heatmap ──────────────────────────────────────
    path('api/risk/scores/',           RiskScoreListView.as_view(),   name='risk-scores'),
    path('api/risk/scores/<str:area>/', RiskScoreDetailView.as_view(), name='risk-score-detail'),
    path('api/risk/heatmap/',          HeatmapView.as_view(),         name='risk-heatmap'),

    # ─── Predictions ────────────────────────────────────────────────
    path('api/risk/predictions/',      PredictionListView.as_view(), name='predictions'),
    path('api/risk/predictions/run/',  PredictionRunView.as_view(),  name='prediction-run'),

    # ─── Analytics ──────────────────────────────────────────────────
    path('api/analytics/temporal/',    TemporalPatternsView.as_view(), name='analytics-temporal'),
]

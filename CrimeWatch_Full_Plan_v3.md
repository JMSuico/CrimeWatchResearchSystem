# ═══════════════════════════════════════════════════════════════════════
# CRIMEWATCH — COMPLETE SYSTEM ARCHITECTURE & IMPLEMENTATION PLAN
# Frontend (Next.js App Router) + Backend (Django Vertical Slice)
# Version: 3.0 — Full Tech Stack + Packages + Idempotency + Comments
# ═══════════════════════════════════════════════════════════════════════

---

# 📋 SECTION 1 — TECH STACK OVERVIEW

## 🖥️ Frontend Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| Framework | **Next.js** | 14.x (App Router) | SSR, routing, server components, middleware |
| Language | **TypeScript** | 5.x | Type safety across all layers |
| UI Library | **React** | 18.x | Component model, hooks, context |
| Styling | **Tailwind CSS** | 3.4.x | Utility-first CSS, reads CSS variables |
| Components | **shadcn/ui** | latest | Pre-built accessible UI primitives |
| Map Engine | **Leaflet.js** + **react-leaflet** | 1.9.x / 4.x | Interactive crime map, heatmap overlays |
| Charts | **Recharts** | 2.x | Crime trend, analytics, risk charts |
| State | **Zustand** | 4.x | Lightweight global state management |
| HTTP Client | **Axios** | 1.x | API calls with interceptors + retry logic |
| Form Library | **React Hook Form** | 7.x | Form state + validation |
| Validation | **Zod** | 3.x | Schema validation for forms + API responses |
| Heatmap Layer | **leaflet.heat** | 0.2.x | KDE density heatmap rendering |
| Toast | **sonner** | latest | Toast notifications |
| Icons | **lucide-react** | latest | Icon library |
| Date Utils | **date-fns** | 3.x | Date formatting and manipulation |
| Auth Tokens | **jose** | 5.x | JWT verification (server-side, Edge-compatible) |
| Env Validation | **@t3-oss/env-nextjs** | latest | Type-safe environment variables |

---

## 🐍 Backend Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| Language | **Python** | 3.11+ | Core backend language |
| Framework | **Django** | 4.2.x LTS | Web framework, ORM, migrations, commands |
| REST API | **Django REST Framework (DRF)** | 3.15.x | Serializers, ViewSets, routers, auth |
| API Docs | **drf-spectacular** | 0.27.x | OpenAPI 3 schema generation |
| API UI Tool | **Scalar** (via drf-spectacular) | latest | Modern API docs at `/api/scalar/v1` |
| API Browser | **DRF Browsable API** | built-in DRF | Live API testing at `/api/django/rest/api` |
| Auth | **djangorestframework-simplejwt** | 5.3.x | JWT access + refresh tokens |
| CORS | **django-cors-headers** | 4.x | Allow frontend origin |
| Env Config | **python-decouple** | 3.8.x | Read `.env` variables securely |
| DB Drivers | **mysqlclient** / **psycopg2** / **mssql-django** | latest | MySQL / PostgreSQL / SQL Server |
| ML Prediction | **scikit-learn** | 1.4.x | KNN + Random Forest models |
| Geospatial | **geopy** | 2.4.x | Address → coordinates geocoding |
| Spatial | **Shapely** | 2.x | Geometry + radius zone computation |
| Data | **pandas** | 2.x | Crime data aggregation + pattern analysis |
| NumPy | **numpy** | 1.26.x | Numerical computation for risk scoring |
| Throttling | **django-ratelimit** | 4.x | Rate limiting for idempotent endpoints |

---

# 📦 SECTION 2 — INSTALLATION COMMANDS

## 🖥️ Frontend — npm Install

```bash
# ── Initialize Next.js project ──────────────────────────────────
npx create-next-app@latest Frontend --typescript --tailwind --app --src-dir no --import-alias "@/*"
cd Frontend

# ── shadcn/ui setup ─────────────────────────────────────────────
npx shadcn@latest init
npx shadcn@latest add button input dialog badge card table select tooltip skeleton separator

# ── Map & Heatmap ───────────────────────────────────────────────
npm install leaflet react-leaflet
npm install leaflet.heat
npm install --save-dev @types/leaflet

# ── Charts ──────────────────────────────────────────────────────
npm install recharts

# ── State Management ────────────────────────────────────────────
npm install zustand

# ── HTTP Client ─────────────────────────────────────────────────
npm install axios

# ── Forms + Validation ──────────────────────────────────────────
npm install react-hook-form zod @hookform/resolvers

# ── Auth (JWT — Edge-compatible) ────────────────────────────────
npm install jose

# ── Toast Notifications ─────────────────────────────────────────
npm install sonner

# ── Icons ───────────────────────────────────────────────────────
npm install lucide-react

# ── Date Utilities ──────────────────────────────────────────────
npm install date-fns

# ── Env Validation ──────────────────────────────────────────────
npm install @t3-oss/env-nextjs

# ── Dev Tools ───────────────────────────────────────────────────
npm install --save-dev @types/node @types/react @types/react-dom
```

---

## 🐍 Backend — pip Install

```bash
# ── Create virtual environment ──────────────────────────────────
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# ── Core Django + DRF ───────────────────────────────────────────
pip install django==4.2.*
pip install djangorestframework==3.15.*
pip install django-cors-headers

# ── JWT Authentication ──────────────────────────────────────────
pip install djangorestframework-simplejwt

# ── API Documentation Tools ─────────────────────────────────────
pip install drf-spectacular          # OpenAPI 3 schema generator
# Note: Scalar UI is served via drf-spectacular's UI package
# Accessible at: http://localhost:8000/api/scalar/v1

# ── Environment Config ──────────────────────────────────────────
pip install python-decouple

# ── Database Drivers (install the one you use) ──────────────────
pip install mysqlclient              # XAMPP / MySQL
pip install psycopg2-binary          # PostgreSQL
pip install mssql-django             # SQL Server (SSMS 19)

# ── Geocoding ───────────────────────────────────────────────────
pip install geopy

# ── Geospatial / Spatial Math ───────────────────────────────────
pip install Shapely

# ── Machine Learning (Prediction Engine) ────────────────────────
pip install scikit-learn
pip install pandas
pip install numpy

# ── Rate Limiting (for Idempotency support) ─────────────────────
pip install django-ratelimit

# ── Utility ─────────────────────────────────────────────────────
pip install Pillow                   # Image handling if needed

# ── Save requirements ───────────────────────────────────────────
pip freeze > requirements.txt
```

---

# 🔁 SECTION 3 — IDEMPOTENCY DESIGN

## What Idempotency Means for CrimeWatch

Idempotency ensures that if a client sends the same request multiple times
(network retry, double-click, unstable connection at a municipal station),
the server produces the SAME result and creates NO duplicates.

## HTTP Method Idempotency Rules

| Method | Idempotent? | Used For | Notes |
|--------|------------|----------|-------|
| GET | ✅ Yes | Fetch records, heatmap, predictions | Safe — read only |
| PUT | ✅ Yes | Update a crime record fully | Same input = same result |
| DELETE | ✅ Yes | Remove a record | Deleting twice = still deleted |
| PATCH | ✅ Yes | Partial update (with idempotency key) | Must include key |
| POST | ❌ No (by default) | Create new crime record | Requires Idempotency Key header |

## Idempotency Key Pattern (for POST endpoints)

```
Client sends:
POST /api/crime-records/
Headers:
  Idempotency-Key: uuid-generated-by-client-per-request
  Authorization: Bearer <token>
Body:
  { crime_type, crime_level, location, date_time }

Server behavior:
1. Check if Idempotency-Key exists in cache/db
2. IF EXISTS → return stored response (no duplicate created)
3. IF NEW    → process, store key + response, return response
4. Key expires after 24 hours
```

## Backend Idempotency Implementation

```
# Applied to these endpoints:
POST /api/crime-records/         → Create incident (must be idempotent)
POST /api/users/                 → Create user (must be idempotent)
POST /api/auth/login             → Login (safe — no side effects if duplicate)
POST /api/risk/compute/          → Trigger risk recomputation (idempotent by design)

# Key stored in:
Data/Models/IdempotencyKey.py
  - key: UUID (from client header)
  - response_body: JSON
  - status_code: int
  - created_at: datetime
  - expires_at: datetime (24h TTL)

# Handled in:
Services/Implementations/IdempotencyService.py
  - check_key(key) → stored response | None
  - store_key(key, response, status_code) → void
  - clean_expired_keys() → void (run via management command)

# Middleware for injection:
Helpers/idempotency.py
  - DRF mixin: IdempotencyMixin
  - Applied to: CrimeView, UserView POST handlers
```

## Frontend Idempotency Implementation

```typescript
// lib/api/client.ts
// Every POST request automatically generates + sends Idempotency-Key

import { v4 as uuidv4 } from 'uuid'

// Before each POST, generate a unique key and store in sessionStorage
// On retry, reuse the SAME key so server deduplicates
const getIdempotencyKey = (requestId: string): string => {
  const stored = sessionStorage.getItem(`idem_${requestId}`)
  if (stored) return stored
  const key = uuidv4()
  sessionStorage.setItem(`idem_${requestId}`, key)
  return key
}

// Axios interceptor adds header automatically
axiosInstance.interceptors.request.use((config) => {
  if (config.method === 'post') {
    const requestId = `${config.url}_${JSON.stringify(config.data)}`
    config.headers['Idempotency-Key'] = getIdempotencyKey(requestId)
  }
  return config
})
```

---

# 🔧 SECTION 4 — API TOOLS SETUP

## Tool 1: Scalar V1 API Documentation
- URL: `http://localhost:8000/api/scalar/v1`
- Purpose: Modern, beautiful API docs — test all endpoints with live requests
- File: `API/Docs/scalar_v1.py`

```python
# API/Docs/scalar_v1.py
# Configures Scalar V1 UI using drf-spectacular's schema output
# Scalar reads the OpenAPI 3 schema and renders a modern interactive UI
# Access: http://localhost:8000/api/scalar/v1

from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView
from drf_spectacular.utils import extend_schema

SCALAR_CONFIG = {
    'title': 'CrimeWatch API',
    'description': 'Smart Crime Prediction and Reporting System API',
    'version': '1.0.0',
    'servers': [{'url': 'http://localhost:8000'}],
}
```

```python
# settings.py additions for Scalar
INSTALLED_APPS += ['drf_spectacular']

REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '20/hour',
        'user': '1000/day',
    }
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'CrimeWatch API',
    'DESCRIPTION': 'Smart Crime Prediction & Reporting System',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
}
```

## Tool 2: Django REST Framework Browsable API
- URL: `http://localhost:8000/api/django/rest/api`
- Purpose: Built-in DRF browser — inspect and test endpoints interactively
- File: `API/Docs/drf_docs.py`

```python
# API/Docs/drf_docs.py
# Configures the DRF browsable API interface
# Built-in to Django REST Framework — no extra package needed
# Access: http://localhost:8000/api/django/rest/api

DRF_DOCS_CONFIG = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',  # enables browser UI
    ]
}
```

## URL Registration for Both Tools (settings.py / urls.py)

```python
# urls.py — register both API doc tools
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

urlpatterns = [
    # Scalar V1 — Modern API documentation
    path('api/scalar/v1', SpectacularSwaggerView.as_view(
        url_name='schema',
        template_name='scalar.html'    # custom Scalar template
    ), name='scalar-v1'),

    # DRF Browsable API
    path('api/django/rest/api/', include(router.urls)),

    # OpenAPI schema endpoint (used by both tools)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
]
```

---

# 🗂️ SECTION 5 — COMPLETE FRONTEND STRUCTURE (WITH COMMENTS)

```
Frontend/
│
│  ╔══════════════════════════════════════════════════════╗
│  ║  TECH: Next.js 14 App Router + TypeScript           ║
│  ║  UI: React 18 + Tailwind CSS + shadcn/ui            ║
│  ║  Map: Leaflet.js + react-leaflet + leaflet.heat     ║
│  ║  State: Zustand | HTTP: Axios | Forms: RHF + Zod    ║
│  ╚══════════════════════════════════════════════════════╝
│
├── app/
│   │
│   ├── layout.tsx
│   │   # ════════════════════════════════════════════════
│   │   # MAINLAYOUT — THEME CONTROLLER + PROVIDER ROOT
│   │   # ════════════════════════════════════════════════
│   │   # Role: Root layout — wraps EVERY page in the app
│   │   # Responsibilities:
│   │   #   1. Import CrimeWatchColors from styles/colors/index.ts
│   │   #   2. Generate CSS variable string from color objects
│   │   #   3. Inject CSS vars into <html> tag via dangerouslySetInnerHTML
│   │   #   4. Set base font (not Inter — use Syne or DM Sans)
│   │   #   5. Wrap children with: AuthProvider > MapProvider > ThemeProvider
│   │   #   6. Render global <ToastNotifier /> (Sonner)
│   │   #   7. Set dark mode default via <html className="dark">
│   │   # Flow: Every request → layout.tsx → CSS vars available app-wide
│   │   # Tech: Next.js App Router root layout (persists during navigation)
│   │
│   ├── page.tsx
│   │   # Entry page — Server Component
│   │   # Checks session via lib/auth/session.ts
│   │   # Redirects to /dashboard/overview if authenticated
│   │   # Redirects to /login if not authenticated
│   │   # Flow: Browser → page.tsx → redirect
│   │
│   ├── error.tsx
│   │   # App-level error boundary (Client Component, required by Next.js)
│   │   # Catches unhandled errors from any route
│   │   # Shows user-friendly error screen with retry option
│   │
│   ├── loading.tsx
│   │   # App-level loading skeleton (Server Component)
│   │   # Shown during route transitions
│   │   # Uses skeleton components from components/ui/skeleton.tsx
│   │
│   ├── not-found.tsx
│   │   # 404 page (Server Component)
│   │   # Shown when no route matches
│   │
│   ├── (auth)/
│   │   # Route group — auth pages share no sidebar/topbar layout
│   │   # All pages here are PUBLIC (middleware skips auth check)
│   │   # See: lib/auth/auth-config.ts PUBLIC_PATHS
│   │   │
│   │   ├── layout.tsx
│   │   │   # Auth shell layout — Server Component
│   │   │   # Centered full-screen card layout (no sidebar)
│   │   │   # Redirects already-authenticated users to /overview
│   │   │
│   │   ├── login/page.tsx
│   │   │   # Login page — Server Component wrapper
│   │   │   # Renders <LoginForm /> (Client Component)
│   │   │   # On success: sets session cookie, redirects to /overview
│   │   │   # Flow: LoginForm → useAuth hook → auth.service → POST /api/auth/login
│   │   │   # Idempotency: login POST is safe (no duplicate side effects)
│   │   │
│   │   ├── forgot-password/page.tsx
│   │   │   # Forgot password — renders email input form
│   │   │   # Flow: form → POST /api/auth/forgot-password
│   │   │
│   │   └── reset-password/page.tsx
│   │       # Reset password — reads token from URL query param
│   │       # Flow: form → POST /api/auth/reset-password?token=xxx
│   │
│   ├── (dashboard)/
│   │   # Route group — ALL pages here are PROTECTED by middleware.ts
│   │   # middleware.ts verifies session and injects x-crimewatch-role header
│   │   # Admin-only paths blocked for OFFICER role (see auth-config.ts)
│   │   │
│   │   ├── layout.tsx
│   │   │   # Dashboard shell — Server Component
│   │   │   # Reads role from request headers (injected by middleware.ts)
│   │   │   #   via: lib/auth/get-server-role.ts
│   │   │   # Renders <Sidebar role={role} /> — role-aware nav items
│   │   │   # Renders <Topbar /> — user info, alerts, breadcrumb
│   │   │   # Renders <PageShell> content slot
│   │   │   # Flow: middleware injects role → layout reads it → Sidebar renders
│   │   │
│   │   ├── overview/page.tsx
│   │   │   # Dashboard overview — Server Component (fetches KPIs server-side)
│   │   │   # Renders: StatCard × 4, AlertPanel, TrendChart, RecentIncidentsFeed
│   │   │   # Data: GET /api/dashboard/summary (fetched on server, no loading flash)
│   │   │   # Shows: total crimes, high-risk zones, new incidents (24h), predictions
│   │   │
│   │   ├── map/page.tsx
│   │   │   # PRIMARY SCREEN — GTA-style Intelligence Map
│   │   │   # Client Component ('use client') — Leaflet needs browser APIs
│   │   │   # Renders: CrimeGeoMap (all map layers stacked in order)
│   │   │   # Layers: BaseTile → BarangayBoundary → Heatmap → DangerZones
│   │   │   #         → PredictionOverlay → CrimeMarkers → HoverCard
│   │   │   # State: useMapStore (Zustand) — active layers, selected area
│   │   │   # Controls: GeoFilterPanel — date range, crime type, CrimeLevel
│   │   │
│   │   ├── encode/page.tsx
│   │   │   # PIPELINE STEP 1 — Incident Encoding Screen
│   │   │   # Client Component — multi-step pipeline form
│   │   │   # Steps: Input → Geocode → Classify → Confirm → Submit
│   │   │   # Shows IncidentPipelineStatus progress bar during each step
│   │   │   # On submit: POST /api/crime-records/ with Idempotency-Key header
│   │   │   # After success: triggers heatmap refresh via useRealTimeSync
│   │   │
│   │   ├── incidents/
│   │   │   ├── page.tsx
│   │   │   │   # Incident list — Server Component (table pre-rendered)
│   │   │   │   # Renders: CrimeTable with server-fetched records
│   │   │   │   # Supports: filter by date, type, CrimeLevel, barangay
│   │   │   │   # OFFICER: sees own station records only
│   │   │   │   # ADMIN: sees all records
│   │   │   │
│   │   │   └── [id]/page.tsx
│   │   │       # Incident detail — Server Component
│   │   │       # Fetches single record: GET /api/crime-records/{id}/
│   │   │       # Shows: geocode pin on mini-map, severity badge, status
│   │   │
│   │   ├── heatmap/page.tsx
│   │   │   # PRIMARY OUTPUT SCREEN — Risk Visualization
│   │   │   # Client Component — map rendering needs browser
│   │   │   # Left panel: HeatmapRiskPanel, BarangayRiskTable, RiskLevelFilter
│   │   │   # Right: Full map with HeatmapOverlay only (focused view)
│   │   │   # Data: GET /api/risk/heatmap/ → array of {lat, lng, score, classification}
│   │   │   # Colors: reads from var(--color-risk-high/moderate/low)
│   │   │
│   │   ├── prediction/page.tsx
│   │   │   # Hotspot Forecast — Client Component
│   │   │   # Shows: PredictionTable, HotspotForecastCard × 5, PredictionOverlay map
│   │   │   # Settings: PredictionSettingsForm — time window, crime type, threshold
│   │   │   # Data: GET /api/risk/predictions/
│   │   │
│   │   ├── analytics/page.tsx
│   │   │   # Analytics & Trends — Client Component (all charts need browser)
│   │   │   # Shows: CrimeBarChart, CrimeLineChart, RiskPieChart
│   │   │   #        CrimeLevelBreakdown, PeakHourChart, SeasonalTrendChart
│   │   │   # Thesis requirement: temporal detection (peak hours, seasonal trends)
│   │   │   # Data: GET /api/analytics/* — multiple endpoint calls
│   │   │
│   │   ├── reports/page.tsx
│   │   │   # Automated Reports — Server Component (report list pre-fetched)
│   │   │   # Generate: by date range, barangay, crime type
│   │   │   # Export: PDF / CSV via ReportExportButton
│   │   │   # Data: GET /api/reports/ | POST /api/reports/generate/
│   │   │   # Idempotency: generate POST uses Idempotency-Key
│   │   │
│   │   ├── users/page.tsx
│   │   │   # ADMIN ONLY — middleware redirects OFFICER to /403
│   │   │   # User management: create, update, deactivate officers
│   │   │   # Renders: UserTable, UserForm (dialog)
│   │   │   # Data: GET/POST/PUT /api/users/
│   │   │
│   │   ├── audit-logs/page.tsx
│   │   │   # ADMIN ONLY — activity and access tracking
│   │   │   # Shows: AuditTable — who did what, when, from which IP
│   │   │   # Data: GET /api/audit-logs/
│   │   │
│   │   ├── settings/page.tsx
│   │   │   # ADMIN ONLY — system configuration
│   │   │   # Risk threshold settings (overrides .env defaults)
│   │   │   # Geocoding API config, map center (municipal station coordinates)
│   │   │   # Data: GET/PUT /api/settings/
│   │   │
│   │   └── profile/page.tsx
│   │       # Current user profile — both roles can access
│   │       # Change password, update display name
│   │       # Data: GET/PUT /api/users/me/
│   │
│   └── api/
│       └── health/route.ts
│           # Next.js Route Handler — Frontend health check
│           # Returns: { status: 'ok', timestamp }
│           # Used by: uptime monitors, deployment checks
│
│
├── styles/
│   │
│   ├── globals.css
│   │   # Global CSS resets + base styles
│   │   # Scrollbar styling (dark theme)
│   │   # Text selection color
│   │   # Base font-size, line-height
│   │   # DO NOT put color values here — use CSS vars only
│   │
│   ├── map.css
│   │   # Leaflet container overrides
│   │   # Custom marker bubble styles
│   │   # DangerZone circle opacity + pulse animation
│   │   # HoverCard floating positioning
│   │   # Map control button styles
│   │   # DO NOT import — loaded globally via layout.tsx
│   │
│   └── colors/
│       # ══════════════════════════════════════════════════
│       # COLOR SYSTEM — 19 files, all export default
│       # ALL colors defined here — nowhere else in the app
│       # Imported by layout.tsx → injected as CSS variables
│       # Components use CSS vars only: var(--color-xxx)
│       # ══════════════════════════════════════════════════
│       │
│       ├── primary.ts
│       │   # Brand primary — deep navy authority palette
│       │   # Used by: headers, brand elements, active states
│       │   # export default { 50, 100, 200, 500, 600, 700, 900 }
│       │
│       ├── secondary.ts
│       │   # Secondary slate palette
│       │   # Used by: supporting UI, dividers, inactive states
│       │   # export default { 100, 200, 400, 600, 700, 900 }
│       │
│       ├── accent.ts
│       │   # Accent blue — interactive elements
│       │   # Used by: links, focus rings, active borders
│       │   # export default { default, hover, active, muted }
│       │
│       ├── risk.ts
│       │   # ⚠️  SACRED — must match backend RiskService thresholds exactly
│       │   # RED = HIGH (score ≥ 70) | YELLOW = MODERATE (40–69) | GREEN = LOW (< 40)
│       │   # Used by: HeatmapOverlay, DangerZoneCircle, badges, table rows
│       │   # export default { high: {bg,text,border}, moderate, low, thresholds }
│       │
│       ├── crime-level.ts
│       │   # ⚠️  Must match backend CrimeLevel enum exactly
│       │   # Level1=Grave(4) | Level2=LessGrave(3) | Level3=Light(2) | Level4=SpecialLaws(1)
│       │   # Used by: CrimeMarker colors, SeverityWeightBadge, table cells
│       │   # export default { level1: {color, label, weight}, level2, level3, level4 }
│       │
│       ├── background.ts
│       │   # App background palette — dark theme
│       │   # app=darkest | surface=cards/panels | raised=modals | overlay=backdrop
│       │   # export default { app, surface, raised, overlay }
│       │
│       ├── sidebar.ts
│       │   # Sidebar-specific colors
│       │   # bg, hover, active, activeBorder, text, textActive, icon, iconActive
│       │   # export default { bg, hover, active, activeBorder, text, textActive, icon, iconActive }
│       │
│       ├── navbar.ts
│       │   # Topbar-specific colors
│       │   # export default { bg, border, text, icon, alertBadge }
│       │
│       ├── text.ts
│       │   # All text color scales
│       │   # primary, secondary, muted, inverse, danger, success, warning, link
│       │   # export default { primary, secondary, muted, inverse, danger, success, warning, link }
│       │
│       ├── button.ts
│       │   # Button state colors — all variants
│       │   # primary, secondary, danger, ghost, icon (each: bg, hover, active, disabled, text)
│       │   # export default { primary, secondary, danger, ghost, icon }
│       │
│       ├── input.ts
│       │   # Input field colors
│       │   # bg, border, focus, error, success, placeholder, text, label
│       │   # export default { bg, border, focus, error, success, placeholder, text, label }
│       │
│       ├── table.ts
│       │   # Data table colors
│       │   # headerBg, headerText, rowBg, rowAlt, rowHover, border, text, selectedRow
│       │   # export default { headerBg, headerText, rowBg, rowAlt, rowHover, border, text, selectedRow }
│       │
│       ├── card.ts
│       │   # Card component colors
│       │   # bg, border, hover, shadow, headerBg, footerBg
│       │   # export default { bg, border, hover, shadow, headerBg, footerBg }
│       │
│       ├── modal.ts
│       │   # Modal + floating modal colors
│       │   # overlay=backdrop | bg=dialog surface | floating=hover cards/tooltips
│       │   # export default { overlay, bg, border, floating, shadow, header, footer }
│       │
│       ├── border.ts
│       │   # All border colors
│       │   # default, muted, strong, focus, danger, success
│       │   # export default { default, muted, strong, focus, danger, success }
│       │
│       ├── icon.ts
│       │   # Icon color states
│       │   # default, hover, active, muted, danger, success, warning
│       │   # export default { default, hover, active, muted, danger, success, warning }
│       │
│       ├── avatar.ts
│       │   # User avatar colors
│       │   # bg (initials bg), text, border, online indicator, offline indicator
│       │   # export default { bg, text, border, online, offline }
│       │
│       ├── elevation.ts
│       │   # Shadow/elevation scale — used for depth hierarchy
│       │   # sm=subtle | md=cards | lg=modals | xl=full-screen overlays
│       │   # export default { sm, md, lg, xl }
│       │
│       ├── badge.ts
│       │   # Badge color variants
│       │   # info, success, warning, danger, neutral (each: bg, text, border)
│       │   # export default { info, success, warning, danger, neutral }
│       │
│       └── index.ts
│           # ══════════════════════════════════════════
│           # AGGREGATOR — import THIS everywhere else
│           # Imports all 18 color files
│           # Assembles into single CrimeWatchColors object
│           # export default CrimeWatchColors
│           # ══════════════════════════════════════════
│           # Usage: import CrimeWatchColors from '@/styles/colors'
│           # Used by: app/layout.tsx ONLY for CSS var injection
│           # Used by: lib/map/heatmap-colors.ts (risk thresholds)
│           # Used by: lib/map/marker-utils.ts (crime level colors)
│           # Used by: lib/pipeline/severity-mapper.ts (level weights)
│
│
├── components/
│   │
│   ├── ui/
│   │   # shadcn/ui primitive components
│   │   # These read CSS variables — never hardcode colors
│   │   # Install via: npx shadcn@latest add <component>
│   │   ├── button.tsx      # All button variants — reads var(--color-button-*)
│   │   ├── input.tsx       # Text input — reads var(--color-input-*)
│   │   ├── dialog.tsx      # Modal dialog — reads var(--color-modal-*)
│   │   ├── badge.tsx       # Status badges — reads var(--color-badge-*)
│   │   ├── card.tsx        # Card wrapper — reads var(--color-card-*)
│   │   ├── table.tsx       # Data table — reads var(--color-table-*)
│   │   ├── select.tsx      # Dropdown select
│   │   ├── tooltip.tsx     # Hover tooltip — reads var(--color-modal-floating)
│   │   ├── skeleton.tsx    # Loading skeleton
│   │   └── separator.tsx   # Divider line
│   │
│   ├── layout/
│   │   ├── Sidebar.tsx
│   │   │   # Main navigation sidebar
│   │   │   # Receives role prop from (dashboard)/layout.tsx Server Component
│   │   │   # Renders role-aware nav items (hides /users, /audit-logs for OFFICER)
│   │   │   # Active state styling via var(--color-sidebar-active)
│   │   │   # Icons: lucide-react
│   │   │
│   │   ├── Topbar.tsx
│   │   │   # Top navigation bar
│   │   │   # Shows: breadcrumb, user avatar, role badge, alert bell, logout
│   │   │   # Alert bell: reads from AlertPanel data (high-risk zone count)
│   │   │   # Uses: var(--color-navbar-*)
│   │   │
│   │   ├── Footer.tsx
│   │   │   # Bottom bar — version, system status indicator
│   │   │
│   │   └── PageShell.tsx
│   │       # Standard page wrapper
│   │       # Props: title, breadcrumb[], actions (slot for buttons)
│   │       # Used by every dashboard page for consistent layout
│   │
│   ├── auth/
│   │   ├── LoginForm.tsx
│   │   │   # 'use client' — form interactions need browser
│   │   │   # Uses: React Hook Form + Zod validation
│   │   │   # On submit: calls features/auth/hooks/useAuth.ts → auth.service
│   │   │   # POST /api/auth/login — login is safe (idempotent by nature)
│   │   │   # On success: sets httpOnly cookie, redirects to /overview
│   │   │
│   │   ├── RoleGuard.tsx
│   │   │   # 'use client' — cosmetic hide/show only
│   │   │   # ⚠️  NOT a security layer — middleware.ts handles actual security
│   │   │   # Usage: <RoleGuard allowedRoles={['ADMIN']}><AdminButton /></RoleGuard>
│   │   │   # Reads role from: useRole() hook → AuthProvider context
│   │   │
│   │   └── SessionBanner.tsx
│   │       # Shows session expiry warning (e.g., "Session expires in 5 minutes")
│   │       # Reads remaining session time from useSession() hook
│   │
│   ├── dashboard/
│   │   ├── StatCard.tsx
│   │   │   # KPI summary card
│   │   │   # Props: label, value, delta (change), icon, variant
│   │   │   # Variants: default | danger | warning | success
│   │   │   # Colors via: var(--color-card-*), var(--color-text-*)
│   │   │
│   │   ├── AlertPanel.tsx
│   │   │   # Active high-risk zone alert list
│   │   │   # Shows zones with RED classification + alert time
│   │   │   # Links to: /heatmap?area=xxx
│   │   │   # Colors: var(--color-risk-high)
│   │   │
│   │   ├── TrendChart.tsx
│   │   │   # Crime frequency over time — Recharts LineChart
│   │   │   # X-axis: date | Y-axis: incident count
│   │   │   # Supports: daily / weekly / monthly toggle
│   │   │
│   │   ├── ReportSummary.tsx
│   │   │   # Latest generated report summary block
│   │   │   # Shows: report title, date range, top findings
│   │   │
│   │   ├── RiskOverviewWidget.tsx
│   │   │   # Mini heatmap preview on overview page
│   │   │   # Non-interactive — static snapshot of current risk
│   │   │   # Links to: /map or /heatmap
│   │   │
│   │   └── RecentIncidentsFeed.tsx
│   │       # Last 10 encoded incidents feed
│   │       # Shows: crime type, barangay, time, severity badge
│   │
│   ├── map/
│   │   # All map components are 'use client' (Leaflet needs browser APIs)
│   │   # Tech: Leaflet.js + react-leaflet + leaflet.heat
│   │   │
│   │   ├── CrimeGeoMap.tsx
│   │   │   # Main map container — renders all layers in correct Z-order
│   │   │   # Initializes Leaflet map centered on municipal station coordinates
│   │   │   # Layer order (bottom → top):
│   │   │   #   1. TileLayer (OpenStreetMap / satellite)
│   │   │   #   2. BarangayBoundaryLayer
│   │   │   #   3. HeatmapOverlay
│   │   │   #   4. DangerZoneCircle (per RED/YELLOW area)
│   │   │   #   5. PredictionOverlay
│   │   │   #   6. CrimeMarker (per incident)
│   │   │   # State: reads from map-store (Zustand)
│   │   │
│   │   ├── HeatmapOverlay.tsx
│   │   │   # KDE density heatmap layer using leaflet.heat
│   │   │   # Input: array of {lat, lng, weight} from useHeatmap hook
│   │   │   # Colors: gradient mapped to var(--color-risk-low/moderate/high)
│   │   │   # ⚠️  Color values must match backend RiskService thresholds
│   │   │   # Refreshes when: new incident encoded, filter changes
│   │   │
│   │   ├── DangerZoneCircle.tsx
│   │   │   # Draws radius circle around high-risk area centroid
│   │   │   # Radius formula: lib/map/zone-calculator.ts (based on RiskScore)
│   │   │   # Stroke: var(--color-risk-high) for RED, var(--color-risk-moderate) for YELLOW
│   │   │   # Pulse animation on RED zones via map.css
│   │   │
│   │   ├── CrimeMarker.tsx
│   │   │   # Individual incident point marker
│   │   │   # Color by CrimeLevel: Level1=dark-red, Level2=orange, Level3=yellow, Level4=blue
│   │   │   # Colors: var(--color-level-1/2/3/4) from crime-level.ts
│   │   │   # On hover: renders CrimeHoverCard
│   │   │   # On click: focuses map + opens incident detail sidebar
│   │   │
│   │   ├── CrimeHoverCard.tsx
│   │   │   # Floating popup on marker hover — uses modal.floating color
│   │   │   # Shows: Crime Type | CrimeLevel badge | Date/Time | Officer | Status
│   │   │   # Background: var(--color-modal-floating)
│   │   │   # z-index: highest — always on top of other layers
│   │   │
│   │   ├── PredictionOverlay.tsx
│   │   │   # Future hotspot visualization layer — separate from historical heatmap
│   │   │   # Shows predicted zones as pulsing dashed circle markers
│   │   │   # Data: from features/hotspot-prediction/hooks/usePrediction.ts
│   │   │
│   │   ├── BarangayBoundaryLayer.tsx
│   │   │   # Philippine barangay boundary polygons (GeoJSON)
│   │   │   # Fills barangay polygons with risk color based on RiskScore.classification
│   │   │   # On click: shows BarangayRiskPanel for selected barangay
│   │   │   # GeoJSON: lib/map/barangay-utils.ts
│   │   │
│   │   ├── MapLegend.tsx
│   │   │   # Fixed-position legend overlay on map
│   │   │   # Shows: RED/YELLOW/GREEN risk levels + CrimeLevel 1-4 marker icons
│   │   │   # Also shows: prediction zone symbol, barangay boundary explanation
│   │   │
│   │   ├── MapControls.tsx
│   │   │   # Map control bar — layer toggles, zoom buttons, reset view
│   │   │   # Toggles: Heatmap / DangerZones / Predictions / Barangay Boundaries
│   │   │   # Reads/writes: map-store (Zustand) activeLayersMap
│   │   │
│   │   ├── AreaSearch.tsx
│   │   │   # Search by barangay name or address — live search with debounce
│   │   │   # Uses: useDebounce hook (300ms) + lib/map/barangay-utils.ts
│   │   │   # On select: fly map to matching coordinates
│   │   │
│   │   └── GeoFilterPanel.tsx
│   │       # Slide-out filter panel on map page
│   │       # Filters: date range, crime type, CrimeLevel (1/2/3/4), barangay
│   │       # On apply: updates map-store → all layers re-render filtered data
│   │
│   ├── encode/
│   │   # Components for PIPELINE STEP 1 — Incident Encoding
│   │   # Flow: Input → Geocode → Classify → Confirm → Submit → Done
│   │   │
│   │   ├── IncidentEncoderForm.tsx
│   │   │   # Multi-step structured form — 'use client'
│   │   │   # Tech: React Hook Form + Zod schema validation
│   │   │   # Fields: address, date/time, crime type, CrimeLevel (enum dropdown)
│   │   │   # On address change: triggers useGeocode → shows GeocodePreviewMap
│   │   │   # On CrimeLevel select: shows SeverityWeightBadge
│   │   │   # On submit: POST /api/crime-records/ with Idempotency-Key
│   │   │
│   │   ├── GeocodePreviewMap.tsx
│   │   │   # Mini-map showing geocoded pin as user types address
│   │   │   # 'use client' — Leaflet mini-map
│   │   │   # Real-time: debounced address → useGeocode hook → coordinates → pin
│   │   │   # Shows geocode accuracy status badge
│   │   │
│   │   ├── SeverityWeightBadge.tsx
│   │   │   # Visual badge showing severity weight based on CrimeLevel selection
│   │   │   # Level 1 → Weight 4 (Grave) → badge color var(--color-level-1)
│   │   │   # Level 2 → Weight 3 (Less Grave) → var(--color-level-2)
│   │   │   # Level 3 → Weight 2 (Light) → var(--color-level-3)
│   │   │   # Level 4 → Weight 1 (Special Laws) → var(--color-level-4)
│   │   │
│   │   ├── IncidentPipelineStatus.tsx
│   │   │   # Visual pipeline progress tracker
│   │   │   # Steps: [Encoded] → [Geocoded] → [Classified] → [Risk Updated]
│   │   │   # State: reads from encoding-store (Zustand)
│   │   │   # Each step lights up as pipeline advances
│   │   │
│   │   └── IncidentConfirmDialog.tsx
│   │       # Final review dialog before submission
│   │       # Shows: all form values + geocoded location on mini-map + severity weight
│   │       # Confirm button triggers: POST /api/crime-records/ + Idempotency-Key
│   │
│   ├── heatmap/
│   │   ├── HeatmapRiskPanel.tsx
│   │   │   # Side panel listing areas by risk score
│   │   │   # Sorted: highest RiskScore first
│   │   │   # Clicking area: flies map to barangay
│   │   │
│   │   ├── RiskLevelFilter.tsx
│   │   │   # Toggle buttons: show/hide RED / YELLOW / GREEN zones
│   │   │   # Writes to: heatmap-store (Zustand)
│   │   │
│   │   ├── BarangayRiskTable.tsx
│   │   │   # Table: barangay | risk score | classification | last updated
│   │   │   # Sortable columns, classification cell colors via risk CSS vars
│   │   │
│   │   └── RiskScoreGauge.tsx
│   │       # Visual gauge (arc/radial) for selected area's risk score
│   │       # 0–100 scale, color transitions from green → yellow → red
│   │
│   ├── prediction/
│   │   ├── PredictionTable.tsx
│   │   │   # Forecasted hotspot table
│   │   │   # Columns: area, predicted level, time window, confidence %, trend
│   │   │
│   │   ├── PredictionSettingsForm.tsx
│   │   │   # Prediction configuration form
│   │   │   # Settings: time window (7/14/30 days), crime type filter, confidence threshold
│   │   │   # On change: re-fetches prediction data
│   │   │
│   │   ├── HotspotForecastCard.tsx
│   │   │   # Summary card per predicted high-risk area
│   │   │   # Shows: area name, predicted level badge, confidence, trend arrow
│   │   │
│   │   └── PredictionConfidenceBadge.tsx
│   │       # Visual confidence level: High / Medium / Low
│   │       # Color: var(--color-badge-success/warning/danger)
│   │
│   ├── analytics/
│   │   ├── CrimeBarChart.tsx
│   │   │   # Crime type frequency — Recharts BarChart
│   │   │   # X: crime type | Y: count | Color: by CrimeLevel var
│   │   │
│   │   ├── CrimeLineChart.tsx
│   │   │   # Crime trend over time — Recharts LineChart
│   │   │   # Thesis requirement: temporal pattern detection
│   │   │
│   │   ├── RiskPieChart.tsx
│   │   │   # RED/YELLOW/GREEN distribution — Recharts PieChart
│   │   │   # Colors: var(--color-risk-high/moderate/low)
│   │   │
│   │   ├── HeatRiskChart.tsx
│   │   │   # Risk score by area — horizontal bar chart
│   │   │
│   │   ├── CrimeLevelBreakdown.tsx
│   │   │   # Level 1/2/3/4 frequency — maps to backend CrimeLevel enum
│   │   │   # Colors: var(--color-level-1/2/3/4)
│   │   │
│   │   ├── PeakHourChart.tsx
│   │   │   # Crime frequency by hour of day — Recharts AreaChart
│   │   │   # Thesis: temporal detection — identifies peak crime hours
│   │   │
│   │   └── SeasonalTrendChart.tsx
│   │       # Monthly/seasonal crime pattern — Recharts LineChart
│   │       # Thesis: seasonal trend analysis for prediction input
│   │
│   ├── tables/
│   │   ├── CrimeTable.tsx
│   │   │   # Incident records table — sortable, filterable, paginated
│   │   │   # Columns: ID, type, CrimeLevel, date, barangay, officer, status
│   │   │   # Row color by CrimeLevel: var(--color-level-*)
│   │   │
│   │   ├── PredictionTable.tsx
│   │   │   # Predicted hotspot data table
│   │   │
│   │   ├── UserTable.tsx
│   │   │   # Admin-only: user management table
│   │   │   # Columns: name, email, role badge, status, last login, actions
│   │   │
│   │   └── AuditTable.tsx
│   │       # Activity log: user, action, timestamp, IP, outcome
│   │
│   ├── reports/
│   │   ├── ReportGeneratorPanel.tsx
│   │   │   # Report config panel: date range, area, crime type, format (PDF/CSV)
│   │   │   # Trigger: POST /api/reports/generate/ with Idempotency-Key
│   │   │
│   │   ├── ReportPreviewCard.tsx
│   │   │   # Preview generated report summary
│   │   │
│   │   └── ReportExportButton.tsx
│   │       # Export to PDF or CSV — triggers download
│   │
│   └── notifications/
│       ├── ToastNotifier.tsx
│       │   # Global toast system using Sonner
│       │   # Types: success, error, warning, info
│       │   # Mounted in: app/layout.tsx (MainLayout)
│       │   # Called via: toast() function from sonner
│       │
│       ├── RiskAlertBanner.tsx
│       │   # Red full-width banner for active HIGH risk alerts
│       │   # Background: var(--color-risk-high)
│       │   # Shows: area name, risk score, time detected
│       │
│       └── LiveUpdateBadge.tsx
│           # Pulsing indicator showing real-time data sync status
│           # States: syncing / synced / error
│
│
├── features/
│   # Each feature = hooks/ + services/ + types.ts
│   # NEVER call API directly from hooks — use service layer
│   # Flow: Hook → Service → lib/api/ → Axios → Backend
│   │
│   ├── auth/
│   │   ├── hooks/useAuth.ts
│   │   │   # Login, logout, refresh token, current user state
│   │   │   # Calls: auth.service.ts
│   │   │   # Writes: auth-store (Zustand)
│   │   │
│   │   ├── services/auth.service.ts
│   │   │   # POST /api/auth/login   — with Idempotency-Key
│   │   │   # POST /api/auth/logout
│   │   │   # POST /api/auth/refresh
│   │   │   # GET  /api/auth/me
│   │   │
│   │   └── types.ts
│   │       # AuthUser, LoginCredentials, AuthTokens, UserRole enum
│   │
│   ├── incident-encoding/
│   │   # PIPELINE STEP 1
│   │   ├── hooks/useIncidentEncoder.ts
│   │   │   # Multi-step form state, validation, submission
│   │   │   # Manages: encoding-store step progress
│   │   │
│   │   ├── services/incident-encoder.service.ts
│   │   │   # POST /api/crime-records/   — IDEMPOTENT (Idempotency-Key required)
│   │   │
│   │   └── types.ts   # CrimeRecordInput shape
│   │
│   ├── geocoding/
│   │   # PIPELINE STEP 2 — dedicated feature
│   │   ├── hooks/useGeocode.ts
│   │   │   # Address string → {lat, lng, accuracy, status}
│   │   │   # Debounced — 500ms after user stops typing
│   │   │   # Shows: Pending / Locating / Located / Failed status
│   │   │
│   │   ├── services/geocode.service.ts
│   │   │   # POST /api/geocode/   → calls backend geopy geocoding
│   │   │   # GET  /api/geocode/?address=xxx   (idempotent GET)
│   │   │
│   │   └── types.ts   # GeocodeResult: lat, lng, accuracy, status, formattedAddress
│   │
│   ├── crime-classification/
│   │   # PIPELINE STEP 3
│   │   ├── hooks/useCrimeClassification.ts
│   │   │   # Fetch available crime types + CrimeLevels from backend
│   │   │   # Map selection → severity weight via lib/pipeline/severity-mapper.ts
│   │   │
│   │   ├── services/classification.service.ts
│   │   │   # GET /api/crime-levels/      (idempotent — read only)
│   │   │   # GET /api/crime-types/       (idempotent — read only)
│   │   │
│   │   └── types.ts   # CrimeLevel enum, CrimeType, SeverityWeight
│   │
│   ├── risk-scoring/
│   │   # PIPELINE STEP 4
│   │   ├── hooks/useRiskScore.ts
│   │   │   # Fetch risk scores by area
│   │   │   # Reads: risk-store → triggers heatmap refresh
│   │   │
│   │   ├── services/risk-score.service.ts
│   │   │   # GET /api/risk/scores/           (idempotent)
│   │   │   # GET /api/risk/scores/{area}/    (idempotent)
│   │   │
│   │   └── types.ts   # RiskScore: area, score, classification (RED|YELLOW|GREEN)
│   │
│   ├── heatmap-visualization/
│   │   # PIPELINE STEP 5 — PRIMARY OUTPUT
│   │   ├── hooks/useHeatmap.ts
│   │   │   # Fetch heatmap data, manage layer state, sync with filters
│   │   │   # Auto-refresh: useRealTimeSync every 60 seconds
│   │   │
│   │   ├── services/heatmap.service.ts
│   │   │   # GET /api/risk/heatmap/   (idempotent — read only)
│   │   │   # Returns: [{lat, lng, score, classification}]
│   │   │
│   │   └── types.ts   # HeatmapPoint: lat, lng, weight, classification, area
│   │
│   ├── hotspot-prediction/
│   │   # PIPELINE STEP 6
│   │   ├── hooks/usePrediction.ts
│   │   │   # Fetch predictions, manage settings state
│   │   │
│   │   ├── services/prediction.service.ts
│   │   │   # GET  /api/risk/predictions/   (idempotent)
│   │   │   # POST /api/risk/predictions/run/   (idempotent — same params = same result)
│   │   │
│   │   └── types.ts   # PredictionResult, HotspotForecast, PredictionSettings
│   │
│   ├── crime-reports/
│   │   ├── hooks/useCrimeReports.ts
│   │   ├── services/crime-reports.service.ts
│   │   │   # GET    /api/crime-records/          (idempotent)
│   │   │   # POST   /api/crime-records/          (idempotent via Idempotency-Key)
│   │   │   # GET    /api/crime-records/{id}/     (idempotent)
│   │   │   # PUT    /api/crime-records/{id}/     (idempotent)
│   │   │   # DELETE /api/crime-records/{id}/     (idempotent)
│   │   └── types.ts
│   │
│   ├── analytics/
│   │   ├── hooks/useAnalytics.ts
│   │   ├── services/analytics.service.ts
│   │   │   # GET /api/analytics/trends/
│   │   │   # GET /api/analytics/frequency/
│   │   │   # GET /api/analytics/peak-hours/
│   │   │   # GET /api/analytics/seasonal/
│   │   └── types.ts
│   │
│   ├── dashboard/
│   │   ├── hooks/useDashboard.ts
│   │   ├── services/dashboard.service.ts
│   │   │   # GET /api/dashboard/summary/    (idempotent)
│   │   └── types.ts
│   │
│   └── users/
│       ├── hooks/useUsers.ts
│       ├── services/user.service.ts
│       │   # GET    /api/users/        (idempotent)
│       │   # POST   /api/users/        (idempotent via Idempotency-Key)
│       │   # PUT    /api/users/{id}/   (idempotent)
│       │   # DELETE /api/users/{id}/  (idempotent)
│       └── types.ts
│
│
├── lib/
│   │
│   ├── api/
│   │   ├── client.ts
│   │   │   # Axios instance configuration
│   │   │   # Base URL: NEXT_PUBLIC_API_BASE_URL from .env.local
│   │   │   # Default headers: Content-Type, Authorization (from auth-store)
│   │   │   # Request interceptor: auto-add Idempotency-Key to all POST requests
│   │   │   # Response interceptor: handle 401 → refresh token → retry
│   │   │   # Response interceptor: handle 409 (idempotency conflict) → return cached
│   │   │   # Error interceptor: show ToastNotifier on 500/network errors
│   │   │
│   │   ├── endpoints.ts
│   │   │   # ALL API endpoint constants — single source of truth
│   │   │   # export const ENDPOINTS = {
│   │   │   #   AUTH: { LOGIN, LOGOUT, REFRESH, ME, VERIFY },
│   │   │   #   CRIME: { LIST, DETAIL, CREATE, UPDATE, DELETE },
│   │   │   #   RISK: { SCORES, HEATMAP, PREDICTIONS, COMPUTE },
│   │   │   #   ANALYTICS: { TRENDS, FREQUENCY, PEAK_HOURS, SEASONAL },
│   │   │   #   USERS: { LIST, DETAIL, CREATE, UPDATE, DELETE },
│   │   │   #   DASHBOARD: { SUMMARY },
│   │   │   #   REPORTS: { LIST, GENERATE }
│   │   │   # }
│   │   │
│   │   ├── auth.ts        # Auth endpoint wrapper functions
│   │   ├── crime.ts       # Crime endpoint wrapper functions
│   │   ├── risk.ts        # Risk + heatmap endpoint wrappers
│   │   ├── prediction.ts  # Prediction endpoint wrappers
│   │   ├── geocoding.ts   # Geocoding endpoint wrappers
│   │   └── reports.ts     # Reports endpoint wrappers
│   │
│   ├── map/
│   │   ├── map-config.ts
│   │   │   # Default map center (municipal station lat/lng from .env)
│   │   │   # Default zoom level, min/max zoom
│   │   │   # Tile layer URLs (OpenStreetMap / satellite toggle)
│   │   │   # Map bounds (restrict to municipal jurisdiction)
│   │   │
│   │   ├── geocode.ts
│   │   │   # Address → {lat, lng} conversion helper
│   │   │   # Called by: GeocodePreviewMap, features/geocoding/services
│   │   │
│   │   ├── zone-calculator.ts
│   │   │   # DangerZoneCircle radius formula
│   │   │   # Input: RiskScore (0-100)
│   │   │   # Output: radius in meters
│   │   │   # Formula: baseRadius + (score/100 * maxRadius)
│   │   │
│   │   ├── heatmap-colors.ts
│   │   │   # Maps RiskScore to heatmap gradient colors
│   │   │   # Imports: risk.ts from styles/colors/
│   │   │   # ⚠️  Thresholds must match backend RiskService thresholds
│   │   │   # HIGH ≥ 70 | MODERATE 40-69 | LOW < 40
│   │   │
│   │   ├── marker-utils.ts
│   │   │   # CrimeMarker SVG icon generation by CrimeLevel
│   │   │   # Imports: crime-level.ts from styles/colors/
│   │   │   # Returns: Leaflet DivIcon with correct color
│   │   │
│   │   └── barangay-utils.ts
│   │       # Load and parse barangay GeoJSON boundaries
│   │       # Match barangay name to RiskScore.area field
│   │       # Returns polygon feature for BarangayBoundaryLayer
│   │
│   ├── pipeline/
│   │   ├── encoding-validator.ts
│   │   │   # Validates incident form before each pipeline step
│   │   │   # Step 1: all required fields present
│   │   │   # Step 2: geocode result is valid (not null)
│   │   │   # Step 3: CrimeLevel is selected
│   │   │
│   │   ├── pipeline-status.ts
│   │   │   # Pipeline step state machine
│   │   │   # Steps: IDLE | ENCODING | GEOCODING | CLASSIFYING | SUBMITTING | DONE | ERROR
│   │   │   # Reads/writes: encoding-store (Zustand)
│   │   │
│   │   └── severity-mapper.ts
│   │       # Maps CrimeLevel enum → numeric weight for display
│   │       # Imports: crime-level.ts from styles/colors/
│   │       # Level1→4, Level2→3, Level3→2, Level4→1
│   │
│   ├── auth/
│   │   # All server-safe — NO 'use client' in this folder
│   │   │
│   │   ├── session.ts
│   │   │   # Read/write/clear session cookie (httpOnly)
│   │   │   # getSessionToken(cookies): string | null
│   │   │   # setSessionToken(response, token): void
│   │   │   # clearSessionToken(response): void
│   │   │
│   │   ├── verify-token.ts
│   │   │   # Verify JWT token using jose (Edge-compatible)
│   │   │   # verifyToken(token): { valid, role, userId, exp }
│   │   │   # Called by: middleware.ts on every protected request
│   │   │
│   │   ├── get-server-role.ts
│   │   │   # Extract role from request headers injected by middleware
│   │   │   # getServerRole(headers): UserRole | null
│   │   │   # Called by: (dashboard)/layout.tsx Server Component
│   │   │
│   │   └── auth-config.ts
│   │       # PROTECTED_PATHS: all /dashboard/* paths
│   │       # ADMIN_ONLY_PATHS: ['/dashboard/users', '/dashboard/audit-logs', '/dashboard/settings']
│   │       # PUBLIC_PATHS: ['/login', '/forgot-password', '/reset-password']
│   │       # ROLE_REDIRECT: where to send OFFICER if they hit admin path
│   │
│   ├── utils/
│   │   ├── format.ts       # Date/number/risk score formatting helpers
│   │   ├── validators.ts   # Zod schemas for form validation
│   │   ├── risk.ts         # Risk threshold helpers + getRiskClassification(score)
│   │   ├── constants.ts    # App-wide string constants
│   │   └── ph-address.ts   # Philippine address parsing (barangay/municipal format)
│   │
│   └── types/
│       ├── auth.ts         # AuthUser, LoginCredentials, SessionToken, UserRole
│       ├── crime.ts        # CrimeRecord, CrimeType, CrimeLevel (matches backend enum)
│       ├── geo.ts          # Coordinates, Location, GeocodeResult, BarangayFeature
│       ├── risk.ts         # RiskScore, RiskLevel enum (RED|YELLOW|GREEN)
│       ├── prediction.ts   # PredictionResult, HotspotForecast, PredictionSettings
│       ├── dashboard.ts    # DashboardSummary, KPIData, AlertData
│       └── analytics.ts    # TrendPoint, FrequencyData, PeakHourData, SeasonalData
│
│
├── hooks/
│   ├── useSession.ts          # Session token management + expiry tracking
│   ├── useRole.ts             # Returns current user's role from AuthProvider
│   ├── useDebounce.ts         # Debounce hook (used by AreaSearch + geocode)
│   ├── useMapInteractions.ts  # Hover, click, zoom, filter event handlers
│   ├── useRealTimeSync.ts     # Polling interval for heatmap + alerts refresh
│   └── useResponsive.ts       # Responsive breakpoint detection
│
│
├── store/
│   # Tech: Zustand — lightweight, no boilerplate
│   ├── auth-store.ts          # user, role, token, isAuthenticated
│   ├── crime-store.ts         # crime records list + active filters
│   ├── map-store.ts           # active layers, selected area, zoom level, center
│   ├── heatmap-store.ts       # heatmap data points + last refreshed time
│   ├── prediction-store.ts    # prediction results + settings
│   ├── encoding-store.ts      # current pipeline step + form data in progress
│   └── dashboard-store.ts     # KPI data + alert list
│
│
├── context/
│   ├── AuthProvider.tsx       # Provides: user, role, login(), logout() — 'use client'
│   ├── MapProvider.tsx        # Provides: map instance ref — 'use client'
│   └── ThemeProvider.tsx      # Provides: light/dark toggle — 'use client'
│
│
├── middleware.ts
│   # ═══════════════════════════════════════════════════
│   # AUTH DI ENTRY POINT — runs on EVERY request
│   # Tech: Next.js Edge Middleware + jose (JWT verify)
│   # ═══════════════════════════════════════════════════
│   # Flow:
│   #   1. Read crimewatch_session cookie
│   #   2. Call lib/auth/verify-token.ts (Edge-compatible)
│   #   3. If invalid → redirect to /login
│   #   4. If valid → inject role into request header: x-crimewatch-role
│   #   5. Check if path is in ADMIN_ONLY_PATHS (auth-config.ts)
│   #   6. If OFFICER tries admin path → redirect to /dashboard/overview
│   #   7. Pass request to route handler
│   # Matcher: ['/(dashboard)/:path*']  — only protects dashboard routes
│
├── next.config.ts             # Image domains, env exposure, rewrites
├── tailwind.config.ts         # Extends theme with CSS var references
├── tsconfig.json              # Path aliases: @/ → root
├── package.json               # All dependencies listed in Section 2
└── .env.local
    # NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
    # NEXT_PUBLIC_MAP_TILE_URL=https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png
    # NEXT_PUBLIC_GEOCODING_API_KEY=your_key_here
    # NEXT_PUBLIC_RISK_HIGH_THRESHOLD=70
    # NEXT_PUBLIC_RISK_MODERATE_THRESHOLD=40
    # NEXT_PUBLIC_MAP_CENTER_LAT=your_station_lat
    # NEXT_PUBLIC_MAP_CENTER_LNG=your_station_lng
    # AUTH_SECRET=your_jwt_secret
    # AUTH_COOKIE_NAME=crimewatch_session
    # AUTH_TOKEN_EXPIRY=8h
```

---

# 🐍 SECTION 6 — COMPLETE BACKEND STRUCTURE (WITH COMMENTS)

```
Backend/
│
│  ╔══════════════════════════════════════════════════════╗
│  ║  TECH: Python 3.11 + Django 4.2 LTS                ║
│  ║  API: Django REST Framework 3.15                    ║
│  ║  Auth: JWT (simplejwt) | Docs: drf-spectacular     ║
│  ║  ML: scikit-learn | Geo: geopy + Shapely            ║
│  ║  DB: MySQL / PostgreSQL / SQL Server                ║
│  ╚══════════════════════════════════════════════════════╝
│
├── Data/
│   │
│   ├── AppDbContext.py
│   │   # Central database configuration helper
│   │   # Reads .env via python-decouple
│   │   # Connects Django to MySQL / MSSQL / PostgreSQL
│   │   # Used by: settings.py DATABASES config
│   │   # Flow: setup_db.py → .env → AppDbContext.py → settings.py
│   │
│   ├── Models/
│   │   │
│   │   ├── User.py
│   │   │   # Custom User Model extending AbstractBaseUser
│   │   │   # Fields: username, email, password (hashed), role (FK to UserRole enum)
│   │   │   # Role determines: API permissions, dashboard access, visible data
│   │   │   # Used by: UserRepository, authentication.py, JWT payload
│   │   │
│   │   ├── CrimeRecord.py
│   │   │   # Main crime data entity
│   │   │   # Fields: crime_type, crime_level (FK CrimeLevel), date_time,
│   │   │   #         location (FK Location), officer (FK User), status
│   │   │   # Status: OPEN | CLOSED | UNDER_INVESTIGATION
│   │   │   # Used by: CrimeRepository, CrimeService, CrimeSerializer
│   │   │
│   │   ├── Location.py
│   │   │   # Geographic coordinate model
│   │   │   # Fields: address (string), latitude (decimal), longitude (decimal)
│   │   │   # Created by: geocoding step in CrimeService
│   │   │   # Used by: heatmap generation, spatial analysis, map markers
│   │   │
│   │   ├── RiskScore.py
│   │   │   # Computed risk score per area
│   │   │   # Fields: area (barangay name), score (0-100 decimal),
│   │   │   #         classification (RED|YELLOW|GREEN), computed_at (datetime)
│   │   │   # Populated by: RiskService.compute_risk_scores()
│   │   │   # Read by: RiskView, heatmap endpoint
│   │   │
│   │   └── IdempotencyKey.py
│   │       # Idempotency key storage for POST endpoints
│   │       # Fields: key (UUID), response_body (JSON), status_code (int),
│   │       #         endpoint (str), created_at, expires_at (24h TTL)
│   │       # Used by: IdempotencyService, IdempotencyMixin in Helpers
│   │
│   └── Enums/
│       ├── UserRole.py
│       │   # Django TextChoices enumeration for user roles
│       │   # ADMIN = 'ADMIN'   → full system access
│       │   # OFFICER = 'OFFICER' → limited: report, view, encode
│       │   # ⚠️  Frontend must mirror this exactly in lib/types/auth.ts
│       │
│       └── CrimeLevel.py
│           # Django TextChoices for crime severity classification
│           # LEVEL_1 = 'GRAVE'         → weight 4 (e.g., homicide, murder)
│           # LEVEL_2 = 'LESS_GRAVE'    → weight 3 (e.g., serious physical injury)
│           # LEVEL_3 = 'LIGHT'         → weight 2 (e.g., slight physical injury)
│           # LEVEL_4 = 'SPECIAL_LAWS'  → weight 1 (e.g., illegal drugs, VAWC)
│           # ⚠️  Frontend must mirror in lib/types/crime.ts AND styles/colors/crime-level.ts
│
│
├── Repositories/
│   # ONLY database queries here — NO business logic, NO calculations
│   │
│   ├── Interfaces/
│   │   ├── IUserRepository.py
│   │   │   # Abstract base class defining user data operations
│   │   │   # Methods: get_all(), get_by_id(), get_by_email(), add(), update(), delete()
│   │   │
│   │   └── ICrimeRepository.py
│   │       # Abstract base class for crime record operations
│   │       # Methods: get_all(), filter_by_area(), filter_by_date(),
│   │       #          filter_by_level(), add(), update(), delete()
│   │
│   └── Implementations/
│       ├── UserRepository.py
│       │   # Implements IUserRepository using Django ORM
│       │   # All queries use: User.objects.*
│       │   # NO business logic — pure data access
│       │
│       └── CrimeRepository.py
│           # Implements ICrimeRepository using Django ORM
│           # Includes: filter_by_area() for heatmap data aggregation
│           # Annotates with severity weights for risk computation
│           # Used by: CrimeService, RiskService
│
│
├── Services/
│   # CORE BUSINESS LOGIC — all processing happens here
│   # Calls Repository for data — NEVER accesses DB directly
│   │
│   ├── Interfaces/
│   │   ├── IUserService.py
│   │   │   # Abstract class: create_user(), update_user(), get_user(), delete_user()
│   │   │
│   │   ├── ICrimeService.py
│   │   │   # Abstract class: report_crime(), update_crime(), get_crimes(), geocode_address()
│   │   │
│   │   └── IRiskService.py
│   │       # Abstract class: compute_risk_scores(), get_heatmap_data(), run_predictions()
│   │
│   └── Implementations/
│       ├── UserService.py
│       │   # Implements IUserService
│       │   # Handles: password hashing (Django make_password), role assignment,
│       │   #          user validation before create/update
│       │   # Calls: UserRepository (never DB directly)
│       │
│       ├── CrimeService.py
│       │   # Implements ICrimeService
│       │   # Pipeline:
│       │   #   1. Validate crime record input
│       │   #   2. Call geocoding (geopy) → create Location
│       │   #   3. Assign CrimeLevel + severity weight
│       │   #   4. Save via CrimeRepository
│       │   #   5. Trigger RiskService.compute_risk_scores() for affected area
│       │   # Calls: CrimeRepository, RiskService
│       │
│       └── RiskService.py
│           # ═══════════════════════════════════════════
│           # CORE SYSTEM LOGIC — crime prediction engine
│           # ═══════════════════════════════════════════
│           # compute_risk_scores(area):
│           #   → Fetch crimes in area from CrimeRepository
│           #   → Apply severity weights (Level1=4, Level2=3, Level3=2, Level4=1)
│           #   → Formula: risk_score = Σ(frequency_i × weight_i) / normalization_factor
│           #   → Classify: score ≥ 70 → RED | 40-69 → YELLOW | < 40 → GREEN
│           #   → Save to RiskScore model
│           # get_heatmap_data():
│           #   → Return all RiskScore records as {lat, lng, score, classification}
│           # run_predictions():
│           #   → Load historical crime data via CrimeRepository
│           #   → Train/load scikit-learn model (KNN + Random Forest)
│           #   → Forecast high-risk areas for next N days
│           # detect_temporal_patterns():
│           #   → Analyze peak hours, day-of-week, seasonal trends
│           #   → Used by analytics endpoints
│
│
├── Helpers/
│   # Supporting utilities — NOT part of the main flow
│   │
│   ├── authentication.py
│   │   # Login validation — checks credentials against User model
│   │   # Token generation — creates JWT access + refresh tokens (simplejwt)
│   │   # Token verification — validates incoming JWT
│   │   # Session management — handles token refresh
│   │   # Called by: UserView login endpoint, permissions.py
│   │
│   ├── permissions.py
│   │   # DRF custom permission classes
│   │   # IsAdmin: allows only ADMIN role
│   │   # IsOfficer: allows OFFICER and ADMIN
│   │   # Applied to: API Views as permission_classes = [IsAdmin]
│   │   # ⚠️  Works with frontend middleware.ts — both enforce same rules
│   │
│   ├── idempotency.py
│   │   # IdempotencyMixin — applied to POST ViewSets
│   │   # check_idempotency_key(key) → stored response | None
│   │   # store_idempotency_response(key, response, status) → void
│   │   # Applied to: CrimeView (create), UserView (create)
│   │   # Uses: IdempotencyKey model, IdempotencyService
│   │
│   └── redirect.py
│       # Redirects after login based on user role
│       # ADMIN → /api/scalar/v1 or /api/django/rest/api (for API testing)
│       # OFFICER → standard success response
│
│
├── API/
│   # HTTP layer ONLY — no business logic, no DB access
│   │
│   ├── Views/
│   │   │
│   │   ├── UserView.py
│   │   │   # Endpoints: GET/POST /api/users/ | GET/PUT/DELETE /api/users/{id}/
│   │   │   # Permission: IsAdmin (create/update/delete) | IsOfficer (read own)
│   │   │   # POST: uses IdempotencyMixin — duplicate requests return cached response
│   │   │   # Calls: UserService (NEVER UserRepository directly)
│   │   │   # Uses: UserSerializer for request/response
│   │   │
│   │   ├── CrimeView.py
│   │   │   # Endpoints: GET/POST /api/crime-records/ | GET/PUT/DELETE /api/crime-records/{id}/
│   │   │   # Permission: IsOfficer (read + create own) | IsAdmin (all operations)
│   │   │   # POST: IdempotencyMixin — prevents duplicate incident records
│   │   │   # Reads Idempotency-Key from request header
│   │   │   # Calls: CrimeService → triggers full encoding pipeline
│   │   │   # Uses: CrimeSerializer
│   │   │
│   │   └── RiskView.py
│   │       # Endpoints:
│   │       #   GET  /api/risk/scores/          → all RiskScore records (idempotent)
│   │       #   GET  /api/risk/scores/{area}/   → specific area (idempotent)
│   │       #   GET  /api/risk/heatmap/         → heatmap data points (idempotent)
│   │       #   GET  /api/risk/predictions/     → forecasted hotspots (idempotent)
│   │       #   POST /api/risk/predictions/run/ → trigger prediction run (idempotent)
│   │       # Permission: IsOfficer (all risk endpoints readable)
│   │       # Calls: RiskService (NEVER Repository directly)
│   │
│   ├── Serializers/
│   │   ├── UserSerializer.py
│   │   │   # Converts User model ↔ JSON
│   │   │   # Validates: email format, password strength, role values
│   │   │   # Write: excludes password from response (write_only=True)
│   │   │
│   │   └── CrimeSerializer.py
│   │       # Converts CrimeRecord model ↔ JSON
│   │       # Nested: LocationSerializer for lat/lng data
│   │       # Validates: CrimeLevel is valid enum value, date format, required fields
│   │
│   └── Docs/
│       │
│       ├── scalar_v1.py
│       │   # Configures Scalar V1 modern API UI
│       │   # URL: http://localhost:8000/api/scalar/v1
│       │   # Source: OpenAPI schema from drf-spectacular
│       │   # Features: live endpoint testing, request builder, response inspector
│       │   # Uses: custom Scalar HTML template with CrimeWatch branding
│       │
│       └── drf_docs.py
│           # Configures Django REST Framework browsable API
│           # URL: http://localhost:8000/api/django/rest/api
│           # Features: HTML form-based API testing, response browser
│           # Built-in to DRF — enabled by BrowsableAPIRenderer in settings.py
│
│
├── Management/
│   └── Commands/
│       ├── add_migration.py
│       │   # Custom management command: python manage.py add_migration
│       │   # Equivalent to: Django makemigrations
│       │   # Mirrors .NET EF Core: Add-Migration InitialCreate
│       │   # Usage: python manage.py add_migration <migration_name>
│       │
│       ├── update_database.py
│       │   # Custom management command: python manage.py update_database
│       │   # Equivalent to: Django migrate
│       │   # Mirrors .NET EF Core: Update-Database
│       │   # Applies all pending migrations to the selected database
│       │
│       ├── createsuperuser_custom.py
│       │   # Custom management command: python manage.py createsuperuser_custom
│       │   # Default mode: creates admin with preset credentials (for dev)
│       │   # Interactive mode: prompts for username, email, password
│       │   # Sets role: ADMIN automatically
│       │
│       └── clean_idempotency_keys.py
│           # Custom management command: python manage.py clean_idempotency_keys
│           # Deletes expired IdempotencyKey records (older than 24h)
│           # Run via: cron job or periodic task in production
│
│
├── Migrations/
│   # Auto-generated Django migration files
│   # Created by: python manage.py add_migration
│   # Applied by: python manage.py update_database
│   # DO NOT edit manually
│
│
├── settings.py
│   # Main Django configuration — acts like Program.cs + DI container
│   # Configures:
│   #   - INSTALLED_APPS: django, rest_framework, drf_spectacular,
│   #                     corsheaders, Backend (this app)
│   #   - DATABASES: loaded from AppDbContext.py (reads .env)
│   #   - REST_FRAMEWORK: auth classes, permission classes, throttling
│   #   - SPECTACULAR_SETTINGS: API title, version, schema settings
│   #   - CORS_ALLOWED_ORIGINS: frontend URL (http://localhost:3000)
│   #   - SIMPLE_JWT: token lifetimes, signing key
│   #   - MIDDLEWARE: cors, auth, idempotency
│
│
├── manage.py
│   # Django entry point
│   # Supported commands:
│   #   python manage.py add_migration
│   #   python manage.py update_database
│   #   python manage.py createsuperuser_custom
│   #   python manage.py clean_idempotency_keys
│   #   python manage.py runserver
│
│
├── setup_db.py
│   # Interactive database selector
│   # Prompts user to choose: XAMPP (MySQL) | SSMS 19 (SQL Server) | PostgreSQL
│   # Auto-generates .env file with correct DB connection string
│   # Detects OS for path handling (Windows/Linux/Mac)
│   # Run once during project setup: python setup_db.py
│
│
├── requirements.txt
│   # All Python dependencies (generated by: pip freeze > requirements.txt)
│   # Install via: pip install -r requirements.txt
│
│
└── .env
    # DB_ENGINE=django.db.backends.mysql     ← or postgresql, mssql
    # DB_NAME=crimewatch_db
    # DB_USER=root
    # DB_PASSWORD=your_password
    # DB_HOST=localhost
    # DB_PORT=3306
    # SECRET_KEY=your_django_secret_key
    # DEBUG=True
    # ALLOWED_HOSTS=localhost,127.0.0.1
    # CORS_ALLOWED_ORIGINS=http://localhost:3000
    # JWT_ACCESS_TOKEN_LIFETIME=60        ← minutes
    # JWT_REFRESH_TOKEN_LIFETIME=1440     ← minutes (24h)
    # RISK_HIGH_THRESHOLD=70
    # RISK_MODERATE_THRESHOLD=40
    # GEOCODING_API_KEY=your_geocoding_api_key
    # IDEMPOTENCY_KEY_EXPIRY_HOURS=24
```

---

# 📋 SECTION 7 — IMPLEMENTATION PLAN (6 PHASES)

## Phase 1: Foundation
```
Backend:
  1. python setup_db.py → generate .env
  2. pip install -r requirements.txt
  3. Create Data/Models/ (User, CrimeRecord, Location, RiskScore, IdempotencyKey)
  4. Create Data/Enums/ (UserRole, CrimeLevel)
  5. python manage.py add_migration InitialCreate
  6. python manage.py update_database
  7. python manage.py createsuperuser_custom

Frontend:
  8. npx create-next-app@latest → install all packages
  9. Create styles/colors/ — all 19 color files
  10. Build app/layout.tsx (MainLayout) — inject CSS vars
  11. Set up middleware.ts — auth DI
  12. Build lib/auth/ — session, verify-token, get-server-role, auth-config
```

## Phase 2: Auth + Shell
```
Backend:
  13. Helpers/authentication.py + permissions.py + idempotency.py
  14. API/Views/UserView.py + UserSerializer.py
  15. Configure Scalar V1 + DRF browser in settings.py + urls.py
  16. Test: POST /api/auth/login via Scalar V1

Frontend:
  17. (auth)/layout.tsx + login/page.tsx + LoginForm.tsx
  18. (dashboard)/layout.tsx — reads injected role
  19. Sidebar.tsx + Topbar.tsx + PageShell.tsx
  20. features/auth/ — useAuth hook + auth.service
```

## Phase 3: Core Pipeline (Thesis Steps 1-5)
```
Backend:
  21. Repositories: IUserRepository + UserRepository + ICrimeRepository + CrimeRepository
  22. Services: IUserService + UserService + ICrimeService + CrimeService (geocoding via geopy)
  23. IRiskService + RiskService (risk formula + RED/YELLOW/GREEN classification)
  24. API/Views/CrimeView.py + CrimeSerializer.py (with IdempotencyMixin)
  25. API/Views/RiskView.py (heatmap + predictions)

Frontend:
  26. /encode page + all encode/ components
  27. features/geocoding/ + features/crime-classification/
  28. /map page + all map/ components (GTA-style)
  29. /heatmap page + heatmap/ components
  30. features/heatmap-visualization/ + features/risk-scoring/
```

## Phase 4: Prediction + Analytics
```
Backend:
  31. ML model training in RiskService (scikit-learn KNN + Random Forest)
  32. Temporal pattern detection (peak hours, seasonal)
  33. Analytics endpoints

Frontend:
  34. /prediction page + prediction/ components
  35. features/hotspot-prediction/
  36. /analytics page + all chart components (Recharts)
  37. /overview dashboard — StatCards, AlertPanel, TrendChart
```

## Phase 5: Reports + Admin
```
Backend:
  38. Report generation endpoints
  39. Audit logging model + endpoint

Frontend:
  40. /reports page + report/ components
  41. /users page (admin only)
  42. /audit-logs page
  43. /settings page
  44. /profile page
```

## Phase 6: QA + Logging
```
45. Verify all idempotency keys work (test duplicate POST requests)
46. Verify middleware blocks OFFICER from admin paths
47. Verify CSS vars are applied correctly from colors/index.ts
48. Verify risk thresholds match between frontend risk.ts and backend RiskService
49. Test both API tools: Scalar V1 + DRF Browser
50. Update FrontendImplementationLogs.md + FrontendErrorsLog.md
51. Update Backend ImplementationLogs.md + ErrorsLog.md
```

---

# 🎯 DEFENSE LINES

**System**: "CrimeWatch is a full-stack geospatial crime intelligence platform built for Philippine municipal police stations, combining a Django Vertical Slice REST API backend with a Next.js App Router frontend to transform structured incident data through geocoding, severity weighting, risk scoring, and heatmap visualization into a proactive decision-support system."

**Frontend**: "The frontend uses a centralized theme system injected at the MainLayout root, server-side JWT authentication via Next.js middleware dependency injection, and a pipeline-aligned screen architecture built on React, Leaflet, and Recharts."

**Backend**: "The backend follows a strict Vertical Slice Architecture in Django REST Framework — separating Data, Repository, Service, and API layers — with idempotent POST endpoints, drf-spectacular Scalar V1 documentation, and a scikit-learn prediction engine for crime hotspot forecasting."

**Idempotency**: "All mutating API endpoints use client-generated Idempotency Keys to ensure that network retries at unstable municipal police station connections never create duplicate crime records or corrupt risk scores."

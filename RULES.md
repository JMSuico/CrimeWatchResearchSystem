# ═══════════════════════════════════════════════════════════════════════════════
# RULES.md — CRIMEWATCH MASTER SYSTEM RULES
# Covers: Frontend (Next.js 14 App Router) + Backend (Python Django Vertical Slice)
# Project: CrimeWatch — Smart Crime Prediction and Reporting System
# Version: 3.0 — Combined Single File, Zero Omissions
# ═══════════════════════════════════════════════════════════════════════════════

---

# ╔══════════════════════════════════════════════════════════════════╗
# ║                        PART A — FRONTEND                        ║
# ║         Next.js 14 App Router + TypeScript + React 18           ║
# ╚══════════════════════════════════════════════════════════════════╝

---

# 🧠 F1. CORE MISSION — FRONTEND

You are an AI agent working ONLY on the CrimeWatch frontend.

Your job is to:
- Implement frontend features
- Fix frontend issues
- Refactor frontend code
- Extend frontend modules
- Preserve frontend architecture
- Mirror the backend's vertical slice discipline on the frontend side

The frontend MUST stay:
- Next.js 14 App Router + TypeScript
- Vertical Feature Architecture
- Layer-by-layer (Component → Hook → Service → API Client)
- No spaghetti coding
- No skipping layers
- No mixed responsibilities
- No broken flow
- No hardcoded colors — CSS variables only
- No client-side auth security — middleware handles it

---

# 🧠 F2. MANDATORY READING RULE — FRONTEND

Before doing ANYTHING, you MUST:

1. Deep read all relevant `.md` files
2. Deep analyze the file connections and layer flow
3. Deep understand the thesis pipeline and UI responsibilities
4. Read `Skills.md` for HOW to implement, fix, and refactor
5. Follow the frontend structure in `CrimeWatch_Full_Plan_v3.md` as the ONLY allowed structure guide

If the structure, flow, layer responsibility, color system rule, or auth pattern of a file is unclear:
- STOP
- Re-read
- Re-analyze
- Do NOT guess

---

# 🧠 F3. STRICT ARCHITECTURE RULE — FRONTEND

The frontend MUST always follow this flow:

**UI Component → Feature Hook → Feature Service → API Client → Backend Django API**

Response returns upward in reverse order.

You MUST NOT:
- Call `fetch` or `axios` directly from a component
- Put business logic inside a component
- Put API calls directly inside hooks — use the service layer
- Put auth security logic in client components — `ProtectedRoute` is cosmetic only
- Mix map rendering logic with dashboard logic
- Hardcode color values inside components
- Import color files directly in components — use CSS variables only
- Bypass the service layer
- Bypass the hook layer
- Access the API client directly from a page component

Each layer must keep its responsibility only.

---

# 🧩 F4. LAYER RESPONSIBILITIES — FRONTEND

## UI Component Layer (`components/`)
- Display only
- Reads CSS variables for colors — NEVER imports color files
- Receives data via props or hooks
- NO API calls
- NO business logic
- NO auth checks (except cosmetic `RoleGuard`)

## Feature Hook Layer (`features/*/hooks/`)
- Manages state for the feature
- Calls the feature service for data operations
- Writes to Zustand store when global state is needed
- NO direct API calls — use service layer
- NO UI rendering

## Feature Service Layer (`features/*/services/`)
- Makes API calls via `lib/api/client.ts`
- Transforms raw API responses into typed shapes
- Handles errors and returns structured results
- NO state management
- NO UI logic

## API Client Layer (`lib/api/`)
- Axios instance with interceptors
- Auto-attaches Authorization header
- Auto-generates Idempotency-Key for every POST request
- Handles 401 → token refresh → retry
- NO business logic
- NO UI logic

## Store Layer (`store/`)
- Zustand stores for global shared state
- One store per domain: auth, crime, map, heatmap, prediction, encoding, dashboard
- NO API calls
- NO UI logic

## Context Layer (`context/`)
- React Context providers for: Auth, Map instance, Theme
- Wraps the app in `app/layout.tsx`
- NO API calls directly

## Lib Layer (`lib/`)
- Pure utility functions: map, pipeline, auth (server-safe), utils, types
- NO React code
- NO UI rendering
- NO state management

## App Layer (`app/`)
- Page components — Server Components by default
- Client Components (`'use client'`) only when browser APIs are needed (maps, forms, charts)
- Fetches initial data server-side where possible
- Uses layout groups: `(auth)` and `(dashboard)`

## Middleware (`middleware.ts`)
- ONLY auth security guard — runs on every request server-side
- Verifies JWT token from cookie using `lib/auth/verify-token.ts`
- Injects `x-crimewatch-role` header for Server Components to read
- Redirects unauthorized users to `/login`
- Blocks OFFICER role from admin-only paths
- NO UI logic
- NO business logic

---

# 📂 F5. FRONTEND STRUCTURE (STRICT — DO NOT CHANGE)

```
Frontend/
├── app/
│   ├── layout.tsx                ← MAINLAYOUT — theme controller, provider root
│   │                                Imports CrimeWatchColors from styles/colors/index.ts
│   │                                Injects all CSS variables into :root
│   │                                Wraps: AuthProvider > MapProvider > ThemeProvider
│   │                                Renders global <ToastNotifier />
│   ├── page.tsx                  ← Entry redirect → /login or /dashboard/overview
│   ├── error.tsx                 ← App-level error boundary
│   ├── loading.tsx               ← App-level loading skeleton
│   ├── not-found.tsx             ← 404 page
│   │
│   ├── (auth)/                   ← PUBLIC route group — no sidebar/topbar
│   │   ├── layout.tsx            ← Centered card layout, redirects authenticated users
│   │   ├── login/page.tsx        ← Renders LoginForm (Client Component)
│   │   ├── forgot-password/page.tsx
│   │   └── reset-password/page.tsx
│   │
│   ├── (dashboard)/              ← PROTECTED route group — middleware guards all
│   │   ├── layout.tsx            ← Server Component — reads injected role from headers
│   │   │                            Renders Sidebar (role-aware) + Topbar
│   │   ├── overview/page.tsx     ← KPI cards, alerts, trend summary, map preview
│   │   ├── map/page.tsx          ← PRIMARY SCREEN — GTA-style intelligence map
│   │   ├── encode/page.tsx       ← PIPELINE STEP 1 — structured incident encoding
│   │   ├── incidents/
│   │   │   ├── page.tsx          ← Incident table with filters
│   │   │   └── [id]/page.tsx     ← Incident detail view
│   │   ├── heatmap/page.tsx      ← PRIMARY OUTPUT — risk heatmap visualization
│   │   ├── prediction/page.tsx   ← Hotspot forecast + prediction settings
│   │   ├── analytics/page.tsx    ← Charts, trends, temporal analysis
│   │   ├── reports/page.tsx      ← Automated report generation + export
│   │   ├── users/page.tsx        ← ADMIN ONLY — middleware blocks OFFICER
│   │   ├── audit-logs/page.tsx   ← ADMIN ONLY
│   │   ├── settings/page.tsx     ← ADMIN ONLY — risk thresholds, system config
│   │   └── profile/page.tsx      ← Current user profile
│   │
│   └── api/health/route.ts       ← Frontend health check endpoint
│
│
├── styles/
│   ├── globals.css               ← Base resets, scrollbar, selection styles
│   ├── map.css                   ← Leaflet overrides, marker styles, pulse animation
│   │
│   └── colors/                  ← ═══ COLOR SYSTEM FOLDER — 19 files ═══
│       │                            ALL colors defined here — nowhere else
│       │                            Imported by layout.tsx → CSS variables
│       │                            Components use CSS vars ONLY
│       │
│       ├── primary.ts            ← Brand primary — deep navy authority palette
│       │                            export default { 50, 100, 200, 500, 600, 700, 900 }
│       ├── secondary.ts          ← Secondary slate supporting tones
│       │                            export default { 100, 200, 400, 600, 700, 900 }
│       ├── accent.ts             ← Accent blue — interactive elements
│       │                            export default { default, hover, active, muted }
│       ├── risk.ts               ← ⚠️  SACRED — matches backend RiskService thresholds
│       │                            RED ≥ 70 | YELLOW 40–69 | GREEN < 40
│       │                            export default { high, moderate, low, thresholds }
│       ├── crime-level.ts        ← ⚠️  SACRED — matches backend CrimeLevel enum
│       │                            Level1=Grave(4), Level2=LessGrave(3),
│       │                            Level3=Light(2), Level4=SpecialLaws(1)
│       │                            export default { level1, level2, level3, level4 }
│       ├── background.ts         ← app, surface, raised, overlay
│       ├── sidebar.ts            ← bg, hover, active, activeBorder, text, textActive, icon, iconActive
│       ├── navbar.ts             ← bg, border, text, icon, alertBadge
│       ├── text.ts               ← primary, secondary, muted, inverse, danger, success, warning, link
│       ├── button.ts             ← primary, secondary, danger, ghost, icon (each: bg, hover, active, text)
│       ├── input.ts              ← bg, border, focus, error, success, placeholder, text, label
│       ├── table.ts              ← headerBg, headerText, rowBg, rowAlt, rowHover, border, text, selectedRow
│       ├── card.ts               ← bg, border, hover, shadow, headerBg, footerBg
│       ├── modal.ts              ← overlay, bg, border, floating (hover cards), shadow, header, footer
│       ├── border.ts             ← default, muted, strong, focus, danger, success
│       ├── icon.ts               ← default, hover, active, muted, danger, success, warning
│       ├── avatar.ts             ← bg, text, border, online, offline
│       ├── elevation.ts          ← sm, md, lg, xl (shadow scale)
│       ├── badge.ts              ← info, success, warning, danger, neutral (each: bg, text, border)
│       └── index.ts              ← ═══ AGGREGATOR — only this is imported outside colors/ ═══
│                                    Imports all 18 color files
│                                    export default CrimeWatchColors
│                                    Usage: import CrimeWatchColors from '@/styles/colors'
│                                    Used ONLY by: app/layout.tsx for CSS var injection
│                                    Also by: lib/map/heatmap-colors.ts, lib/map/marker-utils.ts,
│                                             lib/pipeline/severity-mapper.ts
│
│
├── components/
│   ├── ui/                       ← shadcn/ui primitives — reads CSS vars, never hardcodes
│   │   ├── button.tsx            ← reads var(--color-button-*)
│   │   ├── input.tsx             ← reads var(--color-input-*)
│   │   ├── dialog.tsx            ← reads var(--color-modal-*)
│   │   ├── badge.tsx             ← reads var(--color-badge-*)
│   │   ├── card.tsx              ← reads var(--color-card-*)
│   │   ├── table.tsx             ← reads var(--color-table-*)
│   │   ├── select.tsx
│   │   ├── tooltip.tsx           ← reads var(--color-modal-floating)
│   │   ├── skeleton.tsx
│   │   └── separator.tsx
│   │
│   ├── layout/
│   │   ├── Sidebar.tsx           ← Receives role prop from Server Component
│   │   │                            Renders role-aware nav (hides admin items for OFFICER)
│   │   │                            Colors: var(--color-sidebar-*)
│   │   ├── Topbar.tsx            ← Breadcrumb, user avatar, alert bell, logout
│   │   │                            Colors: var(--color-navbar-*)
│   │   ├── Footer.tsx            ← Version, system status indicator
│   │   └── PageShell.tsx         ← Standard wrapper: title + breadcrumb + action slot
│   │   # NOTE: ProtectedRoute.tsx REMOVED — middleware.ts handles security
│   │
│   ├── auth/
│   │   ├── LoginForm.tsx         ← 'use client' — React Hook Form + Zod
│   │   │                            POST /api/auth/login on submit
│   │   ├── RoleGuard.tsx         ← 'use client' — cosmetic hide/show ONLY
│   │   │                            ⚠️  NOT a security layer
│   │   └── SessionBanner.tsx     ← Session expiry warning display
│   │
│   ├── dashboard/
│   │   ├── StatCard.tsx          ← KPI card: label, value, delta, icon, variant
│   │   ├── AlertPanel.tsx        ← Active HIGH risk zone alert list
│   │   │                            Colors: var(--color-risk-high)
│   │   ├── TrendChart.tsx        ← Crime frequency over time (Recharts LineChart)
│   │   ├── ReportSummary.tsx     ← Latest generated report summary
│   │   ├── RiskOverviewWidget.tsx← Mini heatmap preview on overview
│   │   └── RecentIncidentsFeed.tsx← Last 10 encoded incidents
│   │
│   ├── map/                      ← ALL 'use client' — Leaflet needs browser APIs
│   │   ├── CrimeGeoMap.tsx       ← Main map container — renders all layers in Z-order:
│   │   │                            1.TileLayer → 2.BarangayBoundary → 3.HeatmapOverlay
│   │   │                            → 4.DangerZoneCircle → 5.PredictionOverlay
│   │   │                            → 6.CrimeMarker → 7.CrimeHoverCard
│   │   ├── HeatmapOverlay.tsx    ← KDE density layer via leaflet.heat
│   │   │                            Colors gradient: risk-low → risk-moderate → risk-high
│   │   ├── DangerZoneCircle.tsx  ← Radius circles from RiskScore
│   │   │                            Pulse animation on RED zones via map.css
│   │   ├── CrimeMarker.tsx       ← Individual incident point — color by CrimeLevel
│   │   │                            Level1=var(--color-level-1) ... Level4=var(--color-level-4)
│   │   ├── CrimeHoverCard.tsx    ← Floating popup on marker hover
│   │   │                            Shows: crime type, CrimeLevel badge, date/time, officer, status
│   │   │                            Background: var(--color-modal-floating)
│   │   ├── PredictionOverlay.tsx ← Future hotspot layer — pulsing dashed markers
│   │   ├── BarangayBoundaryLayer.tsx← PH barangay GeoJSON polygons
│   │   │                            Fills with risk color at opacity by classification
│   │   ├── MapLegend.tsx         ← RED/YELLOW/GREEN + CrimeLevel icons
│   │   ├── MapControls.tsx       ← Layer toggles, zoom, reset — writes to map-store
│   │   ├── AreaSearch.tsx        ← Search barangay/address — debounced 300ms
│   │   └── GeoFilterPanel.tsx    ← Date range, crime type, CrimeLevel, barangay filters
│   │
│   ├── encode/                   ← PIPELINE STEP 1 components
│   │   ├── IncidentEncoderForm.tsx← Multi-step form: React Hook Form + Zod
│   │   │                            Fields: address, date/time, crime type, CrimeLevel
│   │   ├── GeocodePreviewMap.tsx ← Mini-map showing geocoded pin in real-time
│   │   │                            Debounced address → useGeocode → pin display
│   │   ├── SeverityWeightBadge.tsx← Shows weight by CrimeLevel selection
│   │   │                            Level1→4, Level2→3, Level3→2, Level4→1
│   │   ├── IncidentPipelineStatus.tsx← Visual step tracker
│   │   │                            [Encoded] → [Geocoded] → [Classified] → [Risk Updated]
│   │   └── IncidentConfirmDialog.tsx← Final review before submission
│   │
│   ├── heatmap/
│   │   ├── HeatmapRiskPanel.tsx  ← Side panel: areas sorted by risk score descending
│   │   ├── RiskLevelFilter.tsx   ← Toggle: show/hide RED / YELLOW / GREEN zones
│   │   ├── BarangayRiskTable.tsx ← Table: barangay, risk score, classification, last updated
│   │   └── RiskScoreGauge.tsx    ← Arc gauge: 0–100 scale, green→yellow→red
│   │
│   ├── prediction/
│   │   ├── PredictionTable.tsx   ← Forecasted hotspot: area, level, time window, confidence
│   │   ├── PredictionSettingsForm.tsx← Time window (7/14/30d), crime type, threshold
│   │   ├── HotspotForecastCard.tsx← Summary card: area, predicted level, confidence, trend
│   │   └── PredictionConfidenceBadge.tsx← High/Medium/Low confidence indicator
│   │
│   ├── analytics/
│   │   ├── CrimeBarChart.tsx     ← Crime type frequency (Recharts BarChart)
│   │   ├── CrimeLineChart.tsx    ← Crime trend over time (Recharts LineChart)
│   │   ├── RiskPieChart.tsx      ← RED/YELLOW/GREEN distribution (Recharts PieChart)
│   │   ├── HeatRiskChart.tsx     ← Risk score by area horizontal bar
│   │   ├── CrimeLevelBreakdown.tsx← Level 1/2/3/4 frequency — maps to CrimeLevel enum
│   │   ├── PeakHourChart.tsx     ← Crime by hour of day (Recharts AreaChart)
│   │   │                            Thesis: temporal detection
│   │   └── SeasonalTrendChart.tsx← Monthly/seasonal crime pattern
│   │                                Thesis: seasonal trend analysis
│   │
│   ├── tables/
│   │   ├── CrimeTable.tsx        ← Incident records: ID, type, CrimeLevel, date, barangay, status
│   │   │                            Row color by CrimeLevel: var(--color-level-*)
│   │   ├── PredictionTable.tsx   ← Predicted hotspot data table
│   │   ├── UserTable.tsx         ← Admin-only: name, email, role badge, status, last login
│   │   └── AuditTable.tsx        ← Activity log: user, action, timestamp, IP
│   │
│   ├── reports/
│   │   ├── ReportGeneratorPanel.tsx← Config: date range, area, crime type, format (PDF/CSV)
│   │   │                            POST /api/reports/generate/ with Idempotency-Key
│   │   ├── ReportPreviewCard.tsx ← Preview generated report summary
│   │   └── ReportExportButton.tsx← Export to PDF or CSV — triggers download
│   │
│   └── notifications/
│       ├── ToastNotifier.tsx     ← Global Sonner toasts: success, error, warning, info
│       │                            Mounted in app/layout.tsx
│       ├── RiskAlertBanner.tsx   ← Full-width RED banner for active HIGH risk alerts
│       │                            Background: var(--color-risk-high)
│       └── LiveUpdateBadge.tsx   ← Pulsing sync status: syncing / synced / error
│
│
├── features/
│   │   (each feature: hooks/ + services/ + types.ts)
│   │   NEVER call API directly from hooks — use service layer
│   │   Flow: Hook → Service → lib/api/ → Axios → Backend
│   │
│   ├── auth/
│   │   ├── hooks/useAuth.ts         ← Login, logout, refresh token, current user state
│   │   ├── services/auth.service.ts ← POST /api/auth/login | POST /api/auth/logout
│   │   │                               POST /api/auth/refresh | GET /api/auth/me
│   │   └── types.ts                 ← AuthUser, LoginCredentials, AuthTokens, UserRole enum
│   │
│   ├── incident-encoding/           ← PIPELINE STEP 1
│   │   ├── hooks/useIncidentEncoder.ts ← Multi-step form state, validation, submission
│   │   ├── services/incident-encoder.service.ts ← POST /api/crime-records/ (IDEMPOTENT)
│   │   └── types.ts                 ← CrimeRecordInput shape
│   │
│   ├── geocoding/                   ← PIPELINE STEP 2 — dedicated feature
│   │   ├── hooks/useGeocode.ts      ← Address → coordinates, debounced 500ms
│   │   │                               Status: Pending / Locating / Located / Failed
│   │   ├── services/geocode.service.ts ← POST /api/geocode/ | GET /api/geocode/?address=
│   │   └── types.ts                 ← GeocodeResult: lat, lng, accuracy, status, formattedAddress
│   │
│   ├── crime-classification/        ← PIPELINE STEP 3
│   │   ├── hooks/useCrimeClassification.ts ← Fetch crime types + CrimeLevels from backend
│   │   ├── services/classification.service.ts ← GET /api/crime-levels/ | GET /api/crime-types/
│   │   └── types.ts                 ← CrimeLevel enum, CrimeType, SeverityWeight
│   │
│   ├── risk-scoring/                ← PIPELINE STEP 4
│   │   ├── hooks/useRiskScore.ts    ← Fetch risk scores by area, reads risk-store
│   │   ├── services/risk-score.service.ts ← GET /api/risk/scores/ | GET /api/risk/scores/{area}/
│   │   └── types.ts                 ← RiskScore: area, score, classification (RED|YELLOW|GREEN)
│   │
│   ├── heatmap-visualization/       ← PIPELINE STEP 5
│   │   ├── hooks/useHeatmap.ts      ← Heatmap layer state, auto-refresh via useRealTimeSync
│   │   ├── services/heatmap.service.ts ← GET /api/risk/heatmap/
│   │   └── types.ts                 ← HeatmapPoint: lat, lng, weight, classification, area
│   │
│   ├── hotspot-prediction/          ← PIPELINE STEP 6
│   │   ├── hooks/usePrediction.ts   ← Fetch predictions, manage settings state
│   │   ├── services/prediction.service.ts ← GET /api/risk/predictions/
│   │   │                               POST /api/risk/predictions/run/ (IDEMPOTENT)
│   │   └── types.ts                 ← PredictionResult, HotspotForecast, PredictionSettings
│   │
│   ├── crime-reports/
│   │   ├── hooks/useCrimeReports.ts
│   │   ├── services/crime-reports.service.ts ← GET/POST/PUT/DELETE /api/crime-records/
│   │   │                               POST uses Idempotency-Key
│   │   └── types.ts                 ← CrimeRecord full model shape
│   │
│   ├── analytics/
│   │   ├── hooks/useAnalytics.ts
│   │   ├── services/analytics.service.ts ← GET /api/analytics/trends/
│   │   │                                    GET /api/analytics/frequency/
│   │   │                                    GET /api/analytics/peak-hours/
│   │   │                                    GET /api/analytics/seasonal/
│   │   └── types.ts                 ← TrendPoint, FrequencyData, PeakHourData, SeasonalData
│   │
│   ├── dashboard/
│   │   ├── hooks/useDashboard.ts
│   │   ├── services/dashboard.service.ts ← GET /api/dashboard/summary/
│   │   └── types.ts                 ← DashboardSummary, KPIData, AlertData
│   │
│   └── users/
│       ├── hooks/useUsers.ts
│       ├── services/user.service.ts  ← GET/POST/PUT/DELETE /api/users/
│       │                                POST uses Idempotency-Key
│       └── types.ts                  ← User, UserRole types
│
│
├── lib/
│   ├── api/
│   │   ├── client.ts             ← Axios instance — base URL, headers, interceptors
│   │   │                            Auto-adds Idempotency-Key to all POST requests
│   │   │                            Handles 401 → token refresh → retry
│   │   │                            Handles 409 → returns cached response silently
│   │   ├── endpoints.ts          ← ALL endpoint constants — single source of truth
│   │   │                            export const ENDPOINTS = { AUTH, CRIME, RISK, ANALYTICS... }
│   │   ├── auth.ts               ← Auth endpoint wrapper functions
│   │   ├── crime.ts              ← Crime endpoint wrapper functions
│   │   ├── risk.ts               ← Risk + heatmap endpoint wrappers
│   │   ├── prediction.ts         ← Prediction endpoint wrappers
│   │   ├── geocoding.ts          ← Geocoding endpoint wrappers
│   │   └── reports.ts            ← Reports endpoint wrappers
│   │
│   ├── map/
│   │   ├── map-config.ts         ← Default center (station coords), zoom, tile URL, bounds
│   │   ├── geocode.ts            ← Address string → {lat, lng} conversion helper
│   │   ├── zone-calculator.ts    ← DangerZoneCircle radius from RiskScore
│   │   │                            Formula: baseRadius + (score/100 × maxRadius)
│   │   ├── heatmap-colors.ts     ← KDE gradient config — imports from styles/colors/risk.ts
│   │   │                            ⚠️  Must match backend RiskService thresholds
│   │   ├── marker-utils.ts       ← CrimeMarker SVG by CrimeLevel — imports crime-level.ts
│   │   └── barangay-utils.ts     ← Load PH barangay GeoJSON, match to RiskScore.area
│   │
│   ├── pipeline/
│   │   ├── encoding-validator.ts ← Validates each pipeline step before proceeding
│   │   ├── pipeline-status.ts    ← Step state machine: IDLE|ENCODING|GEOCODING|CLASSIFYING
│   │   │                            |SUBMITTING|DONE|ERROR — reads/writes encoding-store
│   │   └── severity-mapper.ts    ← CrimeLevel → numeric weight — imports crime-level.ts
│   │                                Level1→4, Level2→3, Level3→2, Level4→1
│   │
│   ├── auth/                     ← ALL server-safe — NO 'use client'
│   │   ├── session.ts            ← getSessionToken, setSessionToken, clearSessionToken
│   │   │                            Reads/writes httpOnly cookie
│   │   ├── verify-token.ts       ← verifyToken(token) → {valid, role, userId, exp}
│   │   │                            Uses jose (Edge Runtime compatible)
│   │   │                            Called by middleware.ts on every protected request
│   │   ├── get-server-role.ts    ← getServerRole(headers) → UserRole | null
│   │   │                            Reads x-crimewatch-role header injected by middleware
│   │   │                            Called by (dashboard)/layout.tsx Server Component
│   │   └── auth-config.ts        ← PROTECTED_PATHS, ADMIN_ONLY_PATHS, PUBLIC_PATHS
│   │                                ADMIN_ONLY: [/dashboard/users, /dashboard/audit-logs,
│   │                                             /dashboard/settings]
│   │
│   ├── utils/
│   │   ├── format.ts             ← Date, number, risk score formatting
│   │   ├── validators.ts         ← Zod schemas for form validation
│   │   ├── risk.ts               ← Risk threshold helpers, getRiskClassification(score)
│   │   ├── constants.ts          ← App-wide string constants
│   │   └── ph-address.ts         ← Philippine address parsing (barangay/municipal format)
│   │
│   └── types/
│       ├── auth.ts               ← AuthUser, LoginCredentials, SessionToken, UserRole
│       ├── crime.ts              ← CrimeRecord, CrimeType, CrimeLevel (matches backend enum)
│       ├── geo.ts                ← Coordinates, Location, GeocodeResult, BarangayFeature
│       ├── risk.ts               ← RiskScore, RiskLevel enum (RED|YELLOW|GREEN)
│       ├── prediction.ts         ← PredictionResult, HotspotForecast, PredictionSettings
│       ├── dashboard.ts          ← DashboardSummary, KPIData, AlertData
│       └── analytics.ts          ← TrendPoint, FrequencyData, PeakHourData, SeasonalData
│
│
├── hooks/                        ← Shared utility hooks (not feature-specific)
│   ├── useSession.ts             ← Session token management + expiry tracking
│   ├── useRole.ts                ← Returns current user's role from AuthProvider
│   ├── useDebounce.ts            ← Debounce hook (used by AreaSearch + geocode, 300–500ms)
│   ├── useMapInteractions.ts     ← Hover, click, zoom, filter event handlers
│   ├── useRealTimeSync.ts        ← Polling interval for heatmap + alerts refresh
│   └── useResponsive.ts          ← Responsive breakpoint detection
│
│
├── store/                        ← Zustand stores — global state
│   ├── auth-store.ts             ← user, role, token, isAuthenticated
│   ├── crime-store.ts            ← crime records list + active filters
│   ├── map-store.ts              ← active layers, selected area, zoom level, center
│   ├── heatmap-store.ts          ← heatmap data points + last refreshed time
│   ├── prediction-store.ts       ← prediction results + settings
│   ├── encoding-store.ts         ← current pipeline step + in-progress form data
│   └── dashboard-store.ts        ← KPI data + alert list
│
│
├── context/
│   ├── AuthProvider.tsx          ← Provides: user, role, login(), logout() — 'use client'
│   ├── MapProvider.tsx           ← Provides: map instance ref — 'use client'
│   └── ThemeProvider.tsx         ← Provides: light/dark toggle — 'use client'
│
│
├── public/
│   ├── icons/
│   │   ├── crime-markers/        ← Per crime type SVG markers
│   │   └── risk-icons/           ← RED/YELLOW/GREEN zone icons
│   ├── map-styles/               ← Custom tile JSON (dark/satellite), barangay GeoJSON
│   └── logos/
│
│
├── middleware.ts                 ← ═══ AUTH DI ENTRY POINT — runs every request ═══
│                                    1. Read crimewatch_session cookie
│                                    2. Call lib/auth/verify-token.ts (Edge-compatible)
│                                    3. Invalid → redirect to /login
│                                    4. Valid → inject x-crimewatch-role into headers
│                                    5. OFFICER + ADMIN_ONLY_PATH → redirect to /overview
│                                    6. Pass to route handler
│                                    matcher: ['/(dashboard)/:path*']
│
├── next.config.ts                ← Image domains, env exposure, rewrites
├── tailwind.config.ts            ← Extends theme with CSS var references
├── tsconfig.json                 ← Path aliases: @/ → root
├── package.json
└── .env.local
    NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
    NEXT_PUBLIC_MAP_TILE_URL=https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png
    NEXT_PUBLIC_GEOCODING_API_KEY=your_key_here
    NEXT_PUBLIC_RISK_HIGH_THRESHOLD=70
    NEXT_PUBLIC_RISK_MODERATE_THRESHOLD=40
    NEXT_PUBLIC_MAP_CENTER_LAT=your_station_lat
    NEXT_PUBLIC_MAP_CENTER_LNG=your_station_lng
    AUTH_SECRET=your_jwt_secret
    AUTH_COOKIE_NAME=crimewatch_session
    AUTH_TOKEN_EXPIRY=8h
```

---

# 🔄 F6. FILE CONNECTION AND LOGIC RULES — FRONTEND

You must understand and preserve every connection:

- `styles/colors/*.ts` defines color values with `export default`
- `styles/colors/index.ts` aggregates ALL color files into one object
- `app/layout.tsx` imports `index.ts` and injects CSS variables into `:root`
- `components/` reads colors ONLY via CSS variables: `var(--color-xxx)`
- `lib/map/heatmap-colors.ts` may import `styles/colors/risk.ts` (ONLY this map utility)
- `lib/map/marker-utils.ts` may import `styles/colors/crime-level.ts` (ONLY this map utility)
- `lib/pipeline/severity-mapper.ts` may import `styles/colors/crime-level.ts` (ONLY this utility)
- `middleware.ts` calls `lib/auth/verify-token.ts` — never calls auth service directly
- `(dashboard)/layout.tsx` calls `lib/auth/get-server-role.ts` — reads injected header
- `features/*/hooks/` calls `features/*/services/` — never calls `lib/api/client.ts` directly
- `features/*/services/` calls `lib/api/` — never calls backend URLs directly
- `store/` is written by hooks — never by components or services directly
- `context/` provides values from store or external state — wrapped in `app/layout.tsx`

Never break this chain.

---

# 🎨 F7. COLOR SYSTEM RULES (MANDATORY — 7 LAWS)

### Law 1: All colors defined ONLY in `styles/colors/`
No hex, rgb, hsl, or named color value anywhere else in the codebase.
No Tailwind arbitrary values: `bg-[#1e3a5f]` — FORBIDDEN.

### Law 2: Each color file uses `export default`
```typescript
// styles/colors/primary.ts
export default { 500: '#1e3a5f', 900: '#0a1628' }
```

### Law 3: Only `styles/colors/index.ts` is imported outside `colors/`
```typescript
// ✅ CORRECT — in app/layout.tsx
import CrimeWatchColors from '@/styles/colors'

// ❌ WRONG — importing specific file in a component
import risk from '@/styles/colors/risk'
```

### Law 4: Components use CSS variables ONLY
```tsx
// ✅ CORRECT
<div style={{ background: 'var(--color-risk-high)' }} />

// ❌ WRONG
<div style={{ background: '#ef4444' }} />
<div className="bg-red-500" />
```

### Law 5: `risk.ts` is SACRED
- RED/YELLOW/GREEN values and thresholds MUST match backend `RiskService.py`
- `HIGH ≥ 70 | MODERATE 40–69 | LOW < 40`
- NEVER change risk colors for aesthetic reasons

### Law 6: `crime-level.ts` is SACRED
- Level 1/2/3/4 weights and labels MUST match backend `CrimeLevel.py` enum
- NEVER change level mappings without backend alignment

### Law 7: MainLayout is the ONLY injector
`app/layout.tsx` is the only place that reads `styles/colors/index.ts` and injects CSS variables.
No other file injects CSS variables.

---

# 🔐 F8. AUTHENTICATION RULES (MANDATORY — 5 LAWS)

### Law 1: `middleware.ts` is the ONLY security guard
All route protection happens server-side in `middleware.ts`.

### Law 2: Client components are NEVER security layers
`RoleGuard.tsx` hides/shows UI elements cosmetically — NOT a security gate.

### Law 3: Server Components read role from headers
`(dashboard)/layout.tsx` uses `lib/auth/get-server-role.ts`.
Role comes from header injected by `middleware.ts`.
Server Components NEVER decode JWT tokens themselves.

### Law 4: `lib/auth/` is server-safe only
No `'use client'` in any file inside `lib/auth/`.
No browser APIs (localStorage, sessionStorage, document, window).
Uses `jose` for JWT verification (Edge Runtime compatible).

### Law 5: Auth flow is one-way
```
Cookie → middleware.ts → verify-token.ts → inject header
→ (dashboard)/layout.tsx → get-server-role.ts → Sidebar role prop
```
Never reverse or shortcut this flow.

---

# 🔁 F9. IDEMPOTENCY RULES — FRONTEND (4 LAWS)

### Law 1: Axios interceptor handles it automatically
`lib/api/client.ts` interceptor generates and attaches the key.
No component or service manually sets the header.

### Law 2: Key is stable per logical operation
Same user action → same key (stored in sessionStorage by fingerprint).
Network retry → same key reused.
New action → new key generated.

### Law 3: Applies to these POST operations
```
POST /api/crime-records/         → create incident
POST /api/users/                 → create user
POST /api/reports/generate/      → generate report
POST /api/risk/predictions/run/  → trigger prediction
POST /api/auth/login             → login (safe, key still included)
```

### Law 4: On 409 Conflict response
Axios interceptor intercepts 409 and returns the cached response.
No error is shown to the user — silent deduplication.

---

# 🧠 F10. API BACKEND CONTRACT RULES — FRONTEND

### Rule 1: `CrimeLevel` enum must match `Data/Enums/CrimeLevel.py`
```typescript
enum CrimeLevel {
  LEVEL_1 = 'GRAVE', LEVEL_2 = 'LESS_GRAVE',
  LEVEL_3 = 'LIGHT', LEVEL_4 = 'SPECIAL_LAWS'
}
```

### Rule 2: `UserRole` enum must match `Data/Enums/UserRole.py`
```typescript
enum UserRole { ADMIN = 'ADMIN', OFFICER = 'OFFICER' }
```

### Rule 3: `RiskScore` interface must match `Data/Models/RiskScore.py`
```typescript
interface RiskScore {
  area: string; score: number;
  classification: 'RED' | 'YELLOW' | 'GREEN'; computed_at: string;
}
```

### Rule 4: Risk thresholds must match backend `RiskService.py`
`HIGH ≥ 70 | MODERATE 40–69 | LOW < 40`
Stored in `styles/colors/risk.ts` AND `.env.local`.

### Rule 5: If backend model changes → frontend types update immediately

---

# 🧠 F11. FEATURE IMPLEMENTATION RULE — FRONTEND

For every new feature, AI MUST create if needed:

```
1.  lib/types/<domain>.ts
2.  styles/colors/ additions if new UI elements
3.  styles/colors/index.ts update if new color file
4.  app/layout.tsx CSS var injection update
5.  lib/api/endpoints.ts constant
6.  lib/api/<domain>.ts wrapper
7.  features/<n>/services/<n>.service.ts
8.  features/<n>/hooks/use<n>.ts
9.  features/<n>/types.ts
10. store/<domain>-store.ts if global state needed
11. components/<domain>/ component(s)
12. app/(dashboard)/<route>/page.tsx
13. lib/auth/auth-config.ts update if role-restricted
14. Test end-to-end
15. FrontendImplementationLogs.md
```

---

# 🧠 F12. REQUIRED LOGGING — FRONTEND

## `FrontendImplementationLogs.md`
```
Date: | Feature: | Pipeline Step: | Phase: (1-6)
Layer Modified: | Files Created: | Files Modified:
Color Variables Used: | CSS Variables Added:
Auth Layer Touched: | Backend Contract Used:
Idempotency Applied: | UI Impact: | Result:
```

## `FrontendErrorsLog.md`
```
Date: | Error: | File Affected:
Layer: | Root Cause: | Fix Applied: | Prevention Rule:
```

---

# 🧠 F13. CHANGE DISCIPLINE — FRONTEND

- Do one file or one feature at a time
- Follow: types → service → hook → component → page
- Do not mix unrelated changes
- Do not skip logs
- Do not violate color system laws
- Do not violate auth DI laws
- Do not create partial features

---

# 🧠 F14. AI BEHAVIOR RULES — FRONTEND

AI MUST:
- Read ALL files deeply before modifying
- Understand full architecture before coding
- NEVER put logic in the wrong layer
- NEVER bypass Service or Hook layer
- NEVER use hardcoded colors in components
- NEVER import color files directly in components
- NEVER use `ProtectedRoute` or client-side auth for security
- NEVER assume missing dependencies without checking flow first
- NEVER change project structure unless explicitly required
- NEVER change `risk.ts` or `crime-level.ts` without backend alignment

---

# 🧠 F15. FRONTEND TECH STACK

| Layer | Technology | Version |
|-------|-----------|---------|
| Framework | Next.js App Router | 14.x |
| Language | TypeScript | 5.x |
| UI Library | React | 18.x |
| Styling | Tailwind CSS | 3.4.x |
| Components | shadcn/ui | latest |
| Map Engine | Leaflet.js + react-leaflet | 1.9.x / 4.x |
| Heatmap Layer | leaflet.heat | 0.2.x |
| Charts | Recharts | 2.x |
| State | Zustand | 4.x |
| HTTP Client | Axios | 1.x |
| Forms | React Hook Form | 7.x |
| Validation | Zod | 3.x |
| Auth JWT | jose | 5.x |
| Toasts | Sonner | latest |
| Icons | lucide-react | latest |
| Date Utils | date-fns | 3.x |
| Env Validation | @t3-oss/env-nextjs | latest |

---

# 🎯 F16. FRONTEND DEFENSE ONE-LINER

The CrimeWatch frontend is a thesis-driven geospatial decision-support system built on Next.js 14 App Router, using a centralized CSS variable theme system injected at MainLayout, server-side JWT middleware authentication via dependency injection, and a vertical feature architecture — transforming encoded crime incidents through geocoding, severity weighting, risk scoring, heatmap visualization, and predictive hotspot detection into role-based intelligence dashboards for Philippine municipal police commanders.

---
---
---

# ╔══════════════════════════════════════════════════════════════════╗
# ║                        PART B — BACKEND                         ║
# ║       Python 3.11 + Django 4.2 LTS + Vertical Slice             ║
# ╚══════════════════════════════════════════════════════════════════╝

---

# 🧠 B1. CORE MISSION — BACKEND

You are an AI agent working ONLY on the CrimeWatch backend.

Your job is to:
- Implement backend features layer by layer
- Fix backend issues at the correct layer
- Refactor backend code without breaking architecture
- Extend backend modules following the full chain
- Preserve the Vertical Slice Architecture at all times
- Support the thesis pipeline: Encoding → Geocoding → Classification → Risk Scoring → Heatmap → Prediction

The backend MUST stay:
- Python 3.11 + Django 4.2 LTS
- Django REST Framework 3.15
- Vertical Slice Architecture (Data → Repository → Service → API)
- Layer-by-layer — NO skipping
- NO spaghetti coding
- NO mixed responsibilities
- NO broken flow
- NO direct database access outside Repository layer
- NO business logic in API Views
- NO idempotency bypass on POST endpoints

---

# 🧠 B2. MANDATORY READING RULE — BACKEND

Before doing ANYTHING, you MUST:

1. Deep read all relevant `.md` files
2. Deep analyze the file connections and layer flow
3. Deep understand the thesis pipeline and how it maps to each layer
4. Read `Skills.md` for HOW to implement, fix, and refactor
5. Follow the backend structure in `CrimeWatch_Full_Plan_v3.md` as the ONLY allowed structure guide

If the structure, flow, layer responsibility, model contract, or service logic is unclear:
- STOP
- Re-read
- Re-analyze
- Do NOT guess

---

# 🧠 B3. STRICT ARCHITECTURE RULE — BACKEND

The backend MUST always follow this flow:

**API View → Service Layer → Repository Layer → Data Layer → Database**

Response returns upward in reverse order.

You MUST NOT:
- Put business logic in API Views
- Put database queries directly in Services
- Put calculations or business rules in Repositories
- Put route logic or HTTP handling in Models
- Access the database directly from any layer above Repository
- Bypass the Service layer from API Views
- Bypass the Repository layer from Service layer
- Mix layer responsibilities in a single file
- Create spaghetti code across layers
- Skip IdempotencyMixin on POST handlers

---

# 🧩 B4. LAYER RESPONSIBILITIES — BACKEND

## Data Layer (`Data/`)
- Defines database structure via Django models
- Contains enumerations via Django TextChoices
- NO business logic
- NO database querying
- NO API behavior
- NO calculations
- ONLY: model field definitions, meta options, __str__

## Repository Layer (`Repositories/`)
- Handles ALL database access using Django ORM
- Contains CRUD operations and filtered queries
- NO business rules
- NO calculations
- NO API code
- NO service calls
- ONLY: `Model.objects.*` queries, annotated querysets

## Service Layer (`Services/`)
- Contains ALL core business logic
- Handles validation, computation, orchestration
- Calls ONLY Repository layer for data access
- Risk computation logic EXCLUSIVELY in `RiskService.py`
- Geocoding logic in `CrimeService.py` (via geopy)
- ML prediction logic in `RiskService.py` (scikit-learn)
- NO raw database access
- NO HTTP request handling
- NO Django request/response objects

## API Layer (`API/`)
- Exposes RESTful endpoints via DRF ViewSets/APIViews
- Handles HTTP request parsing and response formatting
- Uses Serializers for input validation and output serialization
- Uses `IdempotencyMixin` for ALL POST handlers
- Calls ONLY Service layer
- NO database logic
- NO business calculations
- NO direct model manipulation

## Helpers Layer (`Helpers/`)
- Authentication validation and JWT token handling
- Role-based permission classes for DRF
- Idempotency mixin for POST endpoint protection
- Redirect logic after authentication
- NO database logic
- NO business calculations

## Management Layer (`Management/Commands/`)
- Custom Django management commands only
- NO business logic
- NO HTTP handling

---

# 📂 B5. BACKEND STRUCTURE (STRICT — DO NOT CHANGE)

```
Backend/
│
├── Data/
│   ├── AppDbContext.py           ← Reads .env, configures Django DB connection
│   │                                Used by settings.py DATABASES config
│   │                                Flow: setup_db.py → .env → AppDbContext.py → settings.py
│   ├── Models/
│   │   ├── User.py               ← Custom User extending AbstractBaseUser
│   │   │                            Fields: username, email, password (hashed), role
│   │   │                            Used by: UserRepository, authentication.py, JWT payload
│   │   ├── CrimeRecord.py        ← Main crime data entity
│   │   │                            Fields: crime_type, crime_level (FK CrimeLevel),
│   │   │                                    date_time, location (FK Location),
│   │   │                                    officer (FK User), status
│   │   │                            Status: OPEN | CLOSED | UNDER_INVESTIGATION
│   │   ├── Location.py           ← Geographic coordinate model
│   │   │                            Fields: address, latitude (decimal), longitude (decimal)
│   │   │                            Created by: CrimeService.geocode_address()
│   │   ├── RiskScore.py          ← Computed risk score per area
│   │   │                            Fields: area (barangay), score (0-100),
│   │   │                                    classification (RED|YELLOW|GREEN), computed_at
│   │   │                            Populated by: RiskService.compute_risk_scores()
│   │   └── IdempotencyKey.py     ← Idempotency key storage for POST endpoints
│   │                                Fields: key (UUID), response_body (JSON),
│   │                                        status_code (int), endpoint (str),
│   │                                        created_at, expires_at (24h TTL)
│   │                                Used by: IdempotencyMixin, IdempotencyService
│   └── Enums/
│       ├── UserRole.py           ← Django TextChoices: ADMIN | OFFICER
│       │                            ⚠️  Frontend must mirror in lib/types/auth.ts
│       └── CrimeLevel.py         ← Django TextChoices:
│                                    LEVEL_1='GRAVE'(4) | LEVEL_2='LESS_GRAVE'(3)
│                                    LEVEL_3='LIGHT'(2) | LEVEL_4='SPECIAL_LAWS'(1)
│                                    ⚠️  Frontend must mirror in lib/types/crime.ts
│                                        AND styles/colors/crime-level.ts
│
├── Repositories/
│   ├── Interfaces/
│   │   ├── IUserRepository.py    ← Abstract: get_all, get_by_id, get_by_email, add, update, delete
│   │   └── ICrimeRepository.py   ← Abstract: get_all, filter_by_area, filter_by_date,
│   │                                          filter_by_level, add, update, delete
│   └── Implementations/
│       ├── UserRepository.py     ← Implements IUserRepository via Django ORM
│       │                            All queries: User.objects.*
│       │                            NO business logic — pure data access
│       └── CrimeRepository.py    ← Implements ICrimeRepository via Django ORM
│                                    filter_by_area() used by RiskService
│                                    Annotates with severity weights for aggregation
│
├── Services/
│   ├── Interfaces/
│   │   ├── IUserService.py       ← Abstract: create_user, update_user, get_user, delete_user
│   │   ├── ICrimeService.py      ← Abstract: report_crime, update_crime, get_crimes, geocode_address
│   │   └── IRiskService.py       ← Abstract: compute_risk_scores, get_heatmap_data, run_predictions
│   └── Implementations/
│       ├── UserService.py        ← Implements IUserService
│       │                            Password hashing (Django make_password)
│       │                            Role assignment, user validation
│       │                            Calls: UserRepository (never DB directly)
│       ├── CrimeService.py       ← Implements ICrimeService
│       │                            Pipeline Steps 1-3:
│       │                            1. Validate crime record input
│       │                            2. geocode_address() via geopy → create Location
│       │                            3. Assign CrimeLevel + severity weight → save
│       │                            4. Trigger RiskService.compute_risk_scores(area)
│       │                            Calls: CrimeRepository, RiskService
│       └── RiskService.py        ← ═══ CORE SYSTEM LOGIC ═══
│                                    Pipeline Steps 4-6:
│                                    compute_risk_scores(area):
│                                      → fetch crimes via CrimeRepository
│                                      → Σ(frequency × weight) / normalization × 100
│                                      → classify: ≥70=RED, 40-69=YELLOW, <40=GREEN
│                                      → save to RiskScore model
│                                    get_heatmap_data():
│                                      → return [{area, lat, lng, score, classification}]
│                                    run_predictions(time_window):
│                                      → load historical data from CrimeRepository
│                                      → scikit-learn KNN + Random Forest
│                                      → forecast high-risk areas
│                                    detect_temporal_patterns():
│                                      → peak hours, day-of-week, seasonal analysis
│
├── Helpers/
│   ├── authentication.py         ← Login validation, JWT token generation/verification
│   │                                generate_tokens(user) → {access, refresh, role}
│   │                                verify_credentials(username, password) → User|None
│   │                                Called by: UserView login, permissions.py
│   ├── permissions.py            ← DRF custom permission classes
│   │                                IsAdmin: role == ADMIN only
│   │                                IsOfficer: role in [OFFICER, ADMIN]
│   │                                Applied to views as permission_classes
│   ├── idempotency.py            ← IdempotencyMixin for POST ViewSets
│   │                                check_idempotency_key(key) → cached|None
│   │                                store_idempotency_key(key, response, status) → void
│   │                                Expiry: 24 hours (configurable via settings)
│   └── redirect.py               ← Post-login redirect logic by role
│
├── API/
│   ├── Views/
│   │   ├── UserView.py           ← GET/POST /api/users/ | GET/PUT/DELETE /api/users/{id}/
│   │   │                            Permission: IsAdmin (write) | IsOfficer (read own)
│   │   │                            POST: IdempotencyMixin — prevents duplicate users
│   │   │                            Calls: UserService (NEVER Repository directly)
│   │   ├── CrimeView.py          ← GET/POST /api/crime-records/ | GET/PUT/DELETE /{id}/
│   │   │                            Permission: IsOfficer (create+read own) | IsAdmin (all)
│   │   │                            POST: IdempotencyMixin — prevents duplicate incidents
│   │   │                            Reads Idempotency-Key from request header
│   │   │                            Calls: CrimeService → full encoding pipeline
│   │   └── RiskView.py           ← GET /api/risk/scores/ (idempotent)
│   │                                GET /api/risk/scores/{area}/ (idempotent)
│   │                                GET /api/risk/heatmap/ (idempotent)
│   │                                GET /api/risk/predictions/ (idempotent)
│   │                                POST /api/risk/predictions/run/ (idempotent)
│   │                                Calls: RiskService (NEVER Repository directly)
│   ├── Serializers/
│   │   ├── UserSerializer.py     ← User model ↔ JSON
│   │   │                            password: write_only=True (never in response)
│   │   │                            Validates: email format, role enum values
│   │   └── CrimeSerializer.py    ← CrimeRecord model ↔ JSON
│   │                                Nested LocationSerializer for lat/lng data
│   │                                address: write_only=True (triggers geocoding in service)
│   │                                Validates: CrimeLevel enum, date not in future
│   └── Docs/
│       ├── scalar_v1.py          ← Scalar V1 modern API UI config
│       │                            URL: http://localhost:8000/api/scalar/v1
│       │                            Source: OpenAPI 3 schema from drf-spectacular
│       │                            Features: live testing, request builder
│       └── drf_docs.py           ← DRF Browsable API renderer config
│                                    URL: http://localhost:8000/api/django/rest/api
│                                    Built-in DRF — enabled by BrowsableAPIRenderer
│
├── Management/
│   └── Commands/
│       ├── add_migration.py      ← python manage.py add_migration <name>
│       │                            Equivalent to: Django makemigrations
│       ├── update_database.py    ← python manage.py update_database
│       │                            Equivalent to: Django migrate
│       ├── createsuperuser_custom.py← python manage.py createsuperuser_custom
│       │                            Default mode (dev): preset credentials
│       │                            Interactive mode: prompt for input
│       │                            Sets role: ADMIN automatically
│       └── clean_idempotency_keys.py← python manage.py clean_idempotency_keys
│                                    Deletes IdempotencyKey records where expires_at < now()
│                                    Run as: daily cron job in production
│
├── Migrations/                   ← Auto-generated migration files
│                                    Created by: add_migration | Applied by: update_database
│                                    DO NOT edit manually
│
├── settings.py                   ← Main Django config (acts like Program.cs + DI container)
│                                    INSTALLED_APPS: django, rest_framework, drf_spectacular,
│                                                    corsheaders, Backend
│                                    DATABASES: loaded from AppDbContext.py
│                                    REST_FRAMEWORK: auth, permissions, throttling
│                                    SPECTACULAR_SETTINGS: title, version, schema
│                                    CORS_ALLOWED_ORIGINS: http://localhost:3000
│                                    SIMPLE_JWT: lifetimes, signing key
│                                    RISK_HIGH_THRESHOLD: 70 (from .env)
│                                    RISK_MODERATE_THRESHOLD: 40 (from .env)
│
├── manage.py                     ← Django entry point
│                                    python manage.py add_migration
│                                    python manage.py update_database
│                                    python manage.py createsuperuser_custom
│                                    python manage.py clean_idempotency_keys
│                                    python manage.py runserver
│
├── setup_db.py                   ← Interactive DB selector
│                                    Prompts: MySQL | SQL Server | PostgreSQL
│                                    Auto-generates .env with correct connection string
│                                    Run once: python setup_db.py
│
├── requirements.txt              ← All Python dependencies (pip freeze > requirements.txt)
│
└── .env
    DB_ENGINE=django.db.backends.mysql    ← or postgresql, mssql
    DB_NAME=crimewatch_db
    DB_USER=root
    DB_PASSWORD=your_password
    DB_HOST=localhost
    DB_PORT=3306
    SECRET_KEY=your_django_secret_key
    DEBUG=True
    ALLOWED_HOSTS=localhost,127.0.0.1
    CORS_ALLOWED_ORIGINS=http://localhost:3000
    JWT_ACCESS_TOKEN_LIFETIME=60           ← minutes
    JWT_REFRESH_TOKEN_LIFETIME=1440        ← minutes (24h)
    RISK_HIGH_THRESHOLD=70
    RISK_MODERATE_THRESHOLD=40
    GEOCODING_API_KEY=your_key
    IDEMPOTENCY_KEY_EXPIRY_HOURS=24
```

---

# 🔄 B6. FILE CONNECTION AND LOGIC RULES — BACKEND

- `Data/Enums/` defines enumerations used by Models and Serializers
- `Data/Models/` defines database entities — no logic, only structure
- `Data/AppDbContext.py` reads `.env` and configures Django DB connection
- `Repositories/Interfaces/` defines abstract contracts for all data operations
- `Repositories/Implementations/` implements those contracts with Django ORM
- `Services/Interfaces/` defines abstract contracts for all business operations
- `Services/Implementations/` implements those contracts using Repository calls
- `Helpers/authentication.py` handles JWT token creation and verification
- `Helpers/permissions.py` defines DRF permission classes using UserRole enum
- `Helpers/idempotency.py` provides IdempotencyMixin for POST ViewSets
- `API/Views/` handles HTTP only — calls Services, uses Serializers
- `API/Serializers/` converts models ↔ JSON using DRF ModelSerializer
- `API/Docs/scalar_v1.py` exposes Scalar V1 UI via drf-spectacular schema
- `API/Docs/drf_docs.py` enables DRF browsable API renderer
- `Management/Commands/` extends Django CLI for project-specific operations
- `settings.py` registers apps, configures DRF, JWT, CORS, and Spectacular
- `setup_db.py` generates `.env` based on user's database choice
- `Migrations/` stores auto-generated migration history

Never break this chain.

---

# 🔁 B7. IDEMPOTENCY RULES — BACKEND (6 LAWS)

### Law 1: ALL POST handlers use IdempotencyMixin
```python
# ✅ CORRECT
class CrimeView(IdempotencyMixin, CreateAPIView): ...
# ❌ WRONG
class CrimeView(CreateAPIView): ...
```

### Law 2: Idempotency-Key header is REQUIRED on POST
If missing → return HTTP 400 Bad Request.

### Law 3: Key behavior
```
Key exists + not expired → return stored response (no new record)
Key does not exist → process, store key + response, return
Key expired (> 24h) → treat as new key
```

### Law 4: Applies to these endpoints
```
POST /api/crime-records/         → create incident
POST /api/users/                 → create user
POST /api/reports/generate/      → generate report
POST /api/risk/predictions/run/  → trigger prediction
POST /api/auth/login             → safe, key still required
```

### Law 5: 409 Conflict response format
```python
{ "detail": "Duplicate request detected.",
  "cached_response": {...}, "idempotency_key": "uuid" }
# HTTP 409 Conflict
```

### Law 6: Key cleanup command
```
python manage.py clean_idempotency_keys
→ Deletes expired keys daily (cron in production)
```

---

# 🧩 B8. THESIS PIPELINE RULES — BACKEND

```
Step 1: Incident Encoding   → CrimeView.create() → CrimeService.report_crime()
Step 2: Geocoding           → CrimeService.geocode_address() via geopy → Location model
Step 3: Classification      → CrimeSerializer validates CrimeLevel enum + severity weight
Step 4: Risk Score          → RiskService.compute_risk_scores(area) → RiskScore model
Step 5: Heatmap Output      → RiskView.get_heatmap_data() → [{lat, lng, score, classification}]
Step 6: Prediction          → RiskService.run_predictions() → scikit-learn KNN + Random Forest
```

---

# 🧠 B9. RISK SERVICE RULES (CORE LOGIC — 6 LAWS)

### Law 1: Risk score formula is fixed
```python
risk_score = min((Σ(frequency_i × weight_i) / max_possible) × 100, 100)
weights = { 'GRAVE': 4, 'LESS_GRAVE': 3, 'LIGHT': 2, 'SPECIAL_LAWS': 1 }
```

### Law 2: Classification thresholds are fixed
```python
# MUST match frontend styles/colors/risk.ts AND .env.local
HIGH ≥ 70 → RED | MODERATE 40–69 → YELLOW | LOW < 40 → GREEN
```

### Law 3: Thresholds come from settings
```python
RISK_HIGH_THRESHOLD     = config('RISK_HIGH_THRESHOLD', default=70, cast=int)
RISK_MODERATE_THRESHOLD = config('RISK_MODERATE_THRESHOLD', default=40, cast=int)
```

### Law 4: RiskService NEVER accesses database directly
```python
# ✅ crimes = self.crime_repository.filter_by_area(area)
# ❌ crimes = CrimeRecord.objects.filter(...)
```

### Law 5: Risk recomputation triggered after every new crime record
In `CrimeService.report_crime()` → after save → `self.risk_service.compute_risk_scores(area)`

### Law 6: ML model retrained when data grows significantly
`RiskService.run_predictions()` loads historical data, trains KNN + Random Forest via scikit-learn.

---

# 🔐 B10. AUTHENTICATION AND PERMISSION RULES — BACKEND (5 LAWS)

### Law 1: JWT is the ONLY authentication method
```python
'DEFAULT_AUTHENTICATION_CLASSES': ['rest_framework_simplejwt.authentication.JWTAuthentication']
```

### Law 2: ALL endpoints require authentication except login
```python
'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated']
# Login overrides: permission_classes = [AllowAny]
```

### Law 3: Role-based access uses custom permission classes
```python
# IsAdmin: request.user.role == UserRole.ADMIN
# IsOfficer: request.user.role in [OFFICER, ADMIN]
```

### Law 4: Admin-only endpoints enforce IsAdmin
`POST/PUT/DELETE /api/users/`, `GET /api/audit-logs/`, `PUT /api/settings/`

### Law 5: Token verification ONLY in `Helpers/authentication.py`
Never verify tokens manually in Views or Services.

---

# 🗄️ B11. DATABASE RULES — BACKEND (5 LAWS)

### Law 1: All three databases must be supported
`MySQL (XAMPP) | SQL Server (SSMS 19) | PostgreSQL`

### Law 2: Database selection via `setup_db.py` only

### Law 3: Migration commands
```
python manage.py add_migration <name>   → makemigrations
python manage.py update_database        → migrate
```

### Law 4: NEVER use raw SQL queries
```python
# ✅ User.objects.filter(role=UserRole.ADMIN).all()
# ❌ cursor.execute("SELECT * FROM users WHERE role = 'ADMIN'")
```

### Law 5: All models define `__str__` and `Meta` class
```python
class Meta:
    db_table = 'table_name'
    ordering = ['-created_at']
```

---

# 🌐 B12. API TOOLS RULES — BACKEND (MANDATORY)

### Scalar V1 API Tool
```
URL:     http://localhost:8000/api/scalar/v1
Purpose: Modern API docs — test endpoints, inspect schemas
File:    API/Docs/scalar_v1.py
```

### Django REST Framework Browsable API
```
URL:     http://localhost:8000/api/django/rest/api
Purpose: Quick testing, response inspection, debug
File:    API/Docs/drf_docs.py
```

### Rules:
- Both tools MUST be registered in `urls.py`
- Both tools MUST work after every change
- NEVER disable `BrowsableAPIRenderer` in development

---

# 🧠 B13. FEATURE IMPLEMENTATION RULE — BACKEND

```
1.  Data/Models/<ModelName>.py
2.  Data/Enums/ (if new enum needed)
3.  Register in settings.py INSTALLED_APPS
4.  Repositories/Interfaces/I<n>Repository.py
5.  Repositories/Implementations/<n>Repository.py
6.  Services/Interfaces/I<n>Service.py
7.  Services/Implementations/<n>Service.py
8.  Helpers/permissions.py (if new role rule)
9.  Helpers/idempotency.py check (if POST endpoint)
10. API/Serializers/<n>Serializer.py
11. API/Views/<n>View.py
12. URL registration in urls.py
13. python manage.py add_migration <n>
14. python manage.py update_database
15. Test via Scalar V1 + DRF browser
16. ImplementationLogs.md + ErrorsLog.md
```

---

# 🧠 B14. SERIALIZER RULES — BACKEND (5 LAWS)

### Law 1: All serializers use `ModelSerializer`
### Law 2: Sensitive fields are `write_only=True` (passwords never in responses)
### Law 3: Related models use nested serializers
### Law 4: Enum values validated explicitly in `validate_<field>()`
### Law 5: Serializers live ONLY in `API/Serializers/`

---

# 🧠 B15. REQUIRED LOGGING — BACKEND

## `ImplementationLogs.md`
```
Date: | Feature: | Pipeline Step: | Layer Modified:
Files Created: | Files Modified: | Models Affected: | Enums Affected:
Idempotency Applied: | API Endpoints Added/Modified:
Serializers: | Migration Required: | Risk Logic Changed:
Frontend Contract Impact: | Tested Via: | Result:
```

## `ErrorsLog.md`
```
Date: | Error: | File Affected:
Layer: | Root Cause: | Fix Applied: | Prevention Rule:
```

---

# 🧠 B16. CHANGE DISCIPLINE — BACKEND

- Do one file or one feature at a time
- Follow layer order: Data → Repository → Service → API
- Do not mix unrelated changes
- Do not add models without the full chain
- Do not change RiskService thresholds without frontend alignment
- Do not change CrimeLevel weights without frontend alignment
- Do not bypass logs

---

# 🧠 B17. AI BEHAVIOR RULES — BACKEND

AI MUST:
- Read ALL files deeply before modifying
- Understand the full architecture before coding
- NEVER put business logic in API Views
- NEVER put database queries in Service layer
- NEVER put calculations in Repository layer
- NEVER bypass the Service layer from API Views
- NEVER bypass the Repository layer from Service layer
- NEVER skip IdempotencyMixin on POST handlers
- NEVER use raw SQL — always Django ORM
- NEVER change risk thresholds without updating frontend AND .env
- NEVER change CrimeLevel enum values without updating frontend types
- NEVER assume missing dependencies without checking flow first
- NEVER change structure unless explicitly required

---

# 🧠 B18. BACKEND TECH STACK

| Layer | Technology | Version |
|-------|-----------|---------|
| Language | Python | 3.11+ |
| Framework | Django | 4.2 LTS |
| REST API | Django REST Framework | 3.15 |
| API Docs | drf-spectacular | 0.27 |
| API UI | Scalar V1 (via drf-spectacular) | latest |
| Auth | djangorestframework-simplejwt | 5.3 |
| CORS | django-cors-headers | 4.x |
| Env Config | python-decouple | 3.8 |
| DB (MySQL) | mysqlclient | latest |
| DB (PostgreSQL) | psycopg2-binary | latest |
| DB (SQL Server) | mssql-django | latest |
| ML Prediction | scikit-learn | 1.4 |
| Geocoding | geopy | 2.4 |
| Spatial Math | Shapely | 2.x |
| Data Processing | pandas | 2.x |
| Numerical | numpy | 1.26 |
| Rate Limiting | django-ratelimit | 4.x |

---

# 🚨 B19. FINAL RULE — BACKEND

If any instruction conflicts with:
- The backend structure
- The layer rules
- The idempotency rules
- The risk service rules
- The authentication rules
- The database rules
- The API tool rules
- The logging rules

→ `Rules.md` instructions win.

The backend must remain:
- Clean and layered
- Vertical-slice-disciplined
- Thesis-pipeline-aligned
- Frontend-contract-consistent
- Idempotency-protected
- Free of spaghetti code

---

# 🎯 B20. BACKEND DEFENSE ONE-LINER

The CrimeWatch backend is a thesis-driven Django REST API built on strict Vertical Slice Architecture — separating Data, Repository, Service, and API layers — where RiskService computes severity-weighted crime scores using scikit-learn KNN and Random Forest models, classifies areas as RED/YELLOW/GREEN for heatmap visualization, exposes all endpoints through idempotency-protected DRF views documented via Scalar V1 and the DRF browsable API, supporting MySQL, PostgreSQL, and SQL Server for Philippine municipal police station deployment.

---
---

# ╔══════════════════════════════════════════════════════════════════╗
# ║                    SYSTEM DEFENSE LINES                          ║
# ╚══════════════════════════════════════════════════════════════════╝

**Frontend**: "The CrimeWatch frontend uses a centralized CSS variable theme system injected at MainLayout, server-side JWT middleware DI, and a vertical feature architecture mapping directly to the Django backend's Vertical Slice design."

**Backend**: "The Django Vertical Slice backend processes crime incidents through API → Service → Repository layers, computing severity-weighted risk scores and heatmap classifications that drive the frontend's geospatial intelligence dashboards."

**System**: "CrimeWatch is a full-stack geospatial crime intelligence platform for Philippine municipal police stations — combining structured incident encoding, automated geocoding, heatmap-based risk visualization, and machine learning hotspot prediction into a unified decision-support system, protected by idempotent APIs and role-based access control."

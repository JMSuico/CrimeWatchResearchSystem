# ═══════════════════════════════════════════════════════════════════════════════
# SKILLS.md — CRIMEWATCH MASTER AI ENGINEERING KNOWLEDGE BASE
# Covers: Frontend (Next.js 14 App Router) + Backend (Python Django Vertical Slice)
# Project: CrimeWatch — Smart Crime Prediction and Reporting System
# Version: 3.0 — Combined Single File, Zero Omissions
# ═══════════════════════════════════════════════════════════════════════════════

---

# ╔══════════════════════════════════════════════════════════════════╗
# ║                     PART A — FRONTEND SKILLS                    ║
# ║         Next.js 14 App Router + TypeScript + React 18           ║
# ╚══════════════════════════════════════════════════════════════════╝

---

# 🧠 FS1. PURPOSE — FRONTEND SKILLS

This section defines HOW AI agents should:
- Implement frontend features step by step
- Fix frontend bugs at the correct layer
- Refactor code safely without breaking flow
- Understand the thesis pipeline and map it to the UI
- Preserve the color system, auth DI pattern, and idempotency
- Avoid spaghetti coding
- Support logging discipline

Read together with `Rules.md` and `CrimeWatch_Full_Plan_v3.md` before any frontend work.

---

# 🔍 FS2. THINKING MODEL — FRONTEND (WHO/WHAT/WHERE/WHEN/WHY/HOW)

Before ANY action, AI MUST analyze:

- **WHO**  → Which user role triggers this? Admin or Officer?
- **WHAT** → Which thesis pipeline step? Which layer is affected?
- **WHERE** → Which exact file must be changed?
- **WHEN** → On page load? User action? Real-time update? Form submit?
- **WHY**  → Why is this feature needed? How does it serve the thesis mission?
- **HOW**  → Which layer flow? Component → Hook → Service → API Client?

If any answer is unclear:
- STOP — Re-read the structure — Re-analyze — Do NOT guess

---

# 🏗️ FS3. THESIS PIPELINE MAPPING — FRONTEND

Every UI feature MUST trace back to a thesis pipeline step:

```
Step 1 → Incident Encoding       → /encode page, encode/ components, incident-encoding feature
Step 2 → Geocoding               → GeocodePreviewMap, geocoding feature, lib/map/geocode.ts
Step 3 → Crime Classification    → SeverityWeightBadge, crime-classification feature
Step 4 → Risk Score Computation  → risk-scoring feature, RiskScoreGauge
Step 5 → Heatmap Visualization   → /heatmap page, HeatmapOverlay, heatmap-visualization feature
Step 6 → Hotspot Prediction      → /prediction page, PredictionOverlay, hotspot-prediction feature

Support Screens:
Overview Dashboard  → /overview   → aggregates outputs from all steps
Map Intelligence    → /map        → primary display for steps 4, 5, 6
Analytics           → /analytics  → temporal patterns feeding step 6
Reports             → /reports    → exports outputs from steps 4, 5, 6
```

---

# 🔄 FS4. FLOW UNDERSTANDING — FRONTEND

### Feature flow:
```
UI Component (display only)
    ↓ props / hooks
Feature Hook (state + calls service)
    ↓ service call
Feature Service (calls API client)
    ↓ axios
lib/api/client.ts (Axios instance + interceptors)
    ↓ HTTP
Backend Django API
    ↓ (reverse on response)
Feature Service (maps response to types)
    ↓
Feature Hook (updates Zustand store)
    ↓
UI Component (re-renders with new data)
```

### Color flow:
```
styles/colors/*.ts (export default values)
    ↓
styles/colors/index.ts (aggregates all 18 files)
    ↓
app/layout.tsx (injects as CSS vars into :root)
    ↓
components/*.tsx (reads via var(--color-xxx) ONLY)
```

### Auth flow:
```
Browser Request
    ↓
middleware.ts (reads cookie, verifies JWT via jose, injects x-crimewatch-role header)
    ↓
(dashboard)/layout.tsx Server Component
    ↓ lib/auth/get-server-role.ts reads header
Sidebar.tsx receives role prop (server-rendered)
    ↓
RoleGuard.tsx (cosmetic hide/show only — NOT security)
```

Never reverse or shortcut these flows.

---

# 🧩 FS5. IMPLEMENTATION SKILLS — FRONTEND

When adding a new feature or screen, follow this EXACT order:

```
STEP 1  → Define types in lib/types/<domain>.ts
STEP 2  → Add color vars to styles/colors/ if new UI elements needed
STEP 3  → Update styles/colors/index.ts if new color file added
STEP 4  → Update app/layout.tsx CSS var injection if new colors added
STEP 5  → Add endpoint constant to lib/api/endpoints.ts
STEP 6  → Add wrapper function to lib/api/<domain>.ts
STEP 7  → Create: features/<n>/services/<n>.service.ts
STEP 8  → Create: features/<n>/hooks/use<n>.ts
STEP 9  → Create: features/<n>/types.ts
STEP 10 → Update Zustand store in store/<domain>-store.ts if global state needed
STEP 11 → Build component(s) in components/<domain>/
STEP 12 → Build or update page in app/(dashboard)/<route>/page.tsx
STEP 13 → Update lib/auth/auth-config.ts if route is role-restricted
STEP 14 → Test the feature end-to-end
STEP 15 → Update FrontendImplementationLogs.md
```

Do NOT skip steps. Do NOT create partial features.

---

# 🛠️ FS6. FIXING SKILLS — FRONTEND

```
STEP 1 → Read FrontendErrorsLog.md for similar past issues
STEP 2 → Identify which layer is broken (Layer-to-Fix Mapping below)
STEP 3 → Read broken file + all connected files in the flow
STEP 4 → Trace the exact break — do NOT assume
STEP 5 → Fix ONLY the correct layer
STEP 6 → Verify fix does not break connected layers
STEP 7 → Update FrontendErrorsLog.md
```

### Layer-to-Fix Mapping — Frontend:

| Symptom | Fix Location |
|---------|-------------|
| Wrong color rendered | `styles/colors/<file>.ts` or CSS var not in `layout.tsx` |
| Color not applying | CSS var name mismatch between `layout.tsx` and `var(--color-xxx)` |
| API call not made | `features/<n>/services/<n>.service.ts` or `lib/api/<domain>.ts` |
| Wrong data displayed | `features/<n>/hooks/use<n>.ts` — check transform logic |
| State not updating | `store/<domain>-store.ts` — check write logic in hook |
| Page redirect loop | `middleware.ts` or `lib/auth/auth-config.ts` |
| Role not applied to Sidebar | `(dashboard)/layout.tsx` — check `get-server-role.ts` call |
| Form not validating | Zod schema in `lib/utils/validators.ts` or RHF resolver |
| Map not rendering | `components/map/CrimeGeoMap.tsx` — check `'use client'` + Leaflet init |
| Heatmap wrong colors | `lib/map/heatmap-colors.ts` — check threshold values vs `risk.ts` |
| Duplicate record created | `lib/api/client.ts` — check Idempotency-Key interceptor |
| Auth not protecting route | `middleware.ts` — check matcher config and path rules |
| 401 not refreshing token | `lib/api/client.ts` — check response interceptor retry logic |
| Geocode not showing pin | `components/encode/GeocodePreviewMap.tsx` + geocoding feature hooks |
| Pipeline status stuck | `store/encoding-store.ts` + `lib/pipeline/pipeline-status.ts` |
| Chart not rendering | Check `'use client'` on analytics page + Recharts import |

Never patch blindly. Never fix in the wrong layer.

---

# 🎨 FS7. COLOR SYSTEM SKILL — FRONTEND

### How to add a new color:
```
1. Open relevant styles/colors/<category>.ts (or create new file)
2. Add value with export default:
   export default { ...existing, newKey: '#hexvalue' }
3. If new file: add to styles/colors/index.ts aggregator
4. Add CSS var in app/layout.tsx:
   --color-new-key: ${CrimeWatchColors.newCategory.newKey};
5. Use in component:
   style={{ color: 'var(--color-new-key)' }}
```

### How NOT to add a color:
```
❌ className="text-[#hexvalue]"        — Tailwind arbitrary
❌ style={{ color: '#hexvalue' }}       — hardcoded hex
❌ import risk from '@/styles/colors/risk' — direct component import
❌ const color = '#1e3a5f'             — constant in component
```

### Risk color update checklist (if backend thresholds change):
```
1. Update styles/colors/risk.ts → thresholds: { high: XX, moderate: YY }
2. Update .env.local → NEXT_PUBLIC_RISK_HIGH_THRESHOLD=XX
3. Update lib/map/heatmap-colors.ts → verify threshold references
4. Confirm backend RiskService.py has same thresholds
5. Log in FrontendImplementationLogs.md
```

### Full theme values (what's defined):
```
Primary:    deep navy — 500: #1e3a5f | 900: #0a1628
Secondary:  slate — 400: #94a3b8 | 700: #334155
Accent:     blue — default: #3b82f6 | hover: #2563eb
Risk:       RED #ef4444 | YELLOW #f59e0b | GREEN #22c55e (SACRED)
CrimeLevel: L1 #dc2626 | L2 #ea580c | L3 #ca8a04 | L4 #2563eb (SACRED)
Backgrounds: app #0f172a | surface #1e293b | raised #273444
Sidebar:    bg #0f172a | active #1e3a5f | activeBorder #3b82f6
Text:       primary #f1f5f9 | secondary #94a3b8 | muted #475569
Badges:     info bg #1e3a5f/text #93c5fd | danger bg #7f1d1d/text #fca5a5
Elevation:  sm 0 1px 4px rgba(0,0,0,0.2) → xl 0 16px 48px rgba(0,0,0,0.5)
```

---

# 🔐 FS8. AUTH DI SKILL — FRONTEND

### middleware.ts structure:
```typescript
// 1. Skip PUBLIC_PATHS
// 2. Read crimewatch_session cookie
// 3. verifyToken(token) via jose — if invalid → redirect /login
// 4. If ADMIN_ONLY_PATH + role === OFFICER → redirect /overview
// 5. Inject: response.headers.set('x-crimewatch-role', result.role)
// 6. NextResponse.next()
// matcher: ['/(dashboard)/:path*']
```

### Server Component reads role:
```typescript
// (dashboard)/layout.tsx
import { headers } from 'next/headers'
import { getServerRole } from '@/lib/auth/get-server-role'

export default async function DashboardLayout({ children }) {
  const role = getServerRole(headers())
  return (
    <div>
      <Sidebar role={role} />
      <Topbar />
      <main>{children}</main>
    </div>
  )
}
```

### lib/auth/auth-config.ts paths:
```
PROTECTED_PATHS:  all /dashboard/* paths
ADMIN_ONLY_PATHS: [/dashboard/users, /dashboard/audit-logs, /dashboard/settings]
PUBLIC_PATHS:     [/login, /forgot-password, /reset-password]
```

---

# 🔁 FS9. IDEMPOTENCY SKILL — FRONTEND

### Axios interceptor:
```typescript
// lib/api/client.ts
axiosInstance.interceptors.request.use((config) => {
  if (config.method === 'post') {
    const fingerprint = `${config.url}_${JSON.stringify(config.data)}`
    const storageKey = `idem_${btoa(fingerprint).slice(0, 40)}`
    let key = sessionStorage.getItem(storageKey)
    if (!key) {
      key = uuidv4()
      sessionStorage.setItem(storageKey, key)
    }
    config.headers['Idempotency-Key'] = key
  }
  return config
})

// Handle 409 Conflict — return cached response silently
axiosInstance.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 409) {
      return Promise.resolve({ data: error.response.data.cached_response })
    }
    return Promise.reject(error)
  }
)
```

### When to clear the key:
After successful submission AND user explicitly starts a NEW action (e.g., clearing the encoding form):
```typescript
sessionStorage.removeItem(storageKey)
```

---

# 🗺️ FS10. MAP SYSTEM SKILL — FRONTEND

### Layer Z-order (MUST follow this exactly):
```
1. TileLayer              ← base map tiles (bottom)
2. BarangayBoundaryLayer  ← PH barangay polygons
3. HeatmapOverlay         ← KDE density (leaflet.heat)
4. DangerZoneCircle       ← radius circles (pulse on RED)
5. PredictionOverlay      ← future hotspot dashed markers
6. CrimeMarker            ← individual incident dots
7. CrimeHoverCard         ← floating popup (always on top)
```

### How to add a new map layer:
```
1. Create: components/map/<LayerName>.tsx
2. Add 'use client' directive
3. Use useMap() from react-leaflet
4. Add to CrimeGeoMap.tsx in correct Z-order
5. Add toggle to MapControls.tsx + map-store.ts
6. Log in FrontendImplementationLogs.md
```

### KDE Heatmap gradient:
```typescript
// lib/map/heatmap-colors.ts
import CrimeWatchColors from '@/styles/colors'

export const HEATMAP_GRADIENT = {
  0.0: CrimeWatchColors.risk.low.bg,       // GREEN
  0.5: CrimeWatchColors.risk.moderate.bg,  // YELLOW
  1.0: CrimeWatchColors.risk.high.bg,      // RED
}

export const toHeatWeight = (score: number): number => score / 100
```

### Barangay boundary behavior:
```
- Load GeoJSON from: public/map-styles/barangay-boundaries.json
- Match feature name to RiskScore.area
- RED    → var(--color-risk-high) at 40% opacity
- YELLOW → var(--color-risk-moderate) at 30% opacity
- GREEN  → var(--color-risk-low) at 20% opacity
- On click → BarangayRiskPanel + RiskScoreGauge
```

---

# 🔧 FS11. ENCODING PIPELINE SKILL — FRONTEND

### Step-by-step encode flow:
```
USER FILLS FORM (IncidentEncoderForm)
    ↓
Address field change → debounced 500ms
    ↓
useGeocode → geocode.service → POST /api/geocode/
    ↓
GeocodePreviewMap shows pin (PIPELINE STEP 2)
Status: Pending → Locating → Located / Failed
encoding-store.step = 'GEOCODING'
    ↓
CrimeLevel selected
    ↓
SeverityWeightBadge: Level X → Weight N (PIPELINE STEP 3)
crime-classification → GET /api/crime-levels/
encoding-store.step = 'CLASSIFYING'
    ↓
User reviews → IncidentConfirmDialog
    ↓
Confirm → POST /api/crime-records/ with Idempotency-Key
encoding-store.step = 'SUBMITTING'
    ↓
Success → IncidentPipelineStatus: all steps ✓
encoding-store.step = 'DONE'
useRealTimeSync → heatmap refresh (PIPELINE STEP 5 updates)
    ↓
Form resets → new Idempotency-Key on next action
```

---

# 📊 FS12. ANALYTICS SKILL — FRONTEND

### Chart component pattern:
```typescript
// All analytics components need: 'use client'
// All use Recharts — never hardcode colors

// Thesis temporal patterns to implement:
// PeakHourChart    → X: 0-23 hours    | Y: incident count (Recharts AreaChart)
// SeasonalTrend    → X: Jan-Dec months | Y: incident count (Recharts LineChart)
// CrimeLineChart   → X: dates         | Y: count | daily/weekly/monthly toggle
// CrimeLevelBreakdown → L1/L2/L3/L4 counts, colors: var(--color-level-*)
// RiskPieChart     → RED/YELLOW/GREEN, colors: var(--color-risk-*)
```

---

# 🔧 FS13. REFACTORING SKILL — FRONTEND

```
RULE 1:  Read the current file fully before changing anything
RULE 2:  Identify its layer and responsibility
RULE 3:  Identify what it calls and what calls it
RULE 4:  Preserve all existing API contracts (prop names, return types)
RULE 5:  Reduce duplication — extract shared logic to lib/utils/
RULE 6:  Improve clarity — rename confusing variables
RULE 7:  Keep components thin — move logic to hooks
RULE 8:  Keep services pure — no state, no UI
RULE 9:  Do NOT merge layers
RULE 10: Do NOT rename files unless explicitly required
RULE 11: Log in FrontendImplementationLogs.md
```

---

# 🧪 FS14. DEBUGGING SKILL — FRONTEND

```
1. Read FrontendErrorsLog.md — check if seen before
2. Identify layer using Layer-to-Fix Mapping (FS6)
3. Read broken file + connected files
4. Add console.log at each layer boundary to trace break
5. Fix the smallest correct unit only
6. Verify connected layers still work
7. Remove debug logs
8. Test full flow end-to-end
9. Update FrontendErrorsLog.md
10. Update FrontendImplementationLogs.md if behavior changed
```

Never debug by random editing.

---

# 🌐 FS15. API TOOL SKILL — FRONTEND

### Before writing any feature service, ALWAYS:
```
1. Open Scalar V1: http://localhost:8000/api/scalar/v1
2. Find the endpoint — confirm request shape (fields, types)
3. Confirm the response shape
4. Match types in lib/types/<domain>.ts + features/<n>/types.ts
```

### Scalar V1 = Primary API reference
```
URL: http://localhost:8000/api/scalar/v1
Use: Discover endpoints, test manually, verify idempotency behavior
```

### DRF Browser = Quick debugging
```
URL: http://localhost:8000/api/django/rest/api
Use: Quick testing, check response shapes, verify auth token
```

---

# 📄 FS16. REQUIRED LOGGING SKILL — FRONTEND

### FrontendImplementationLogs.md entry format:
```markdown
## [DATE] — [Feature Name]

- **Pipeline Step**: Step X (or N/A)
- **Phase**: Phase X (1-6)
- **Layer Modified**: Component / Hook / Service / API / Store / Color / Auth
- **Files Created**: (list)
- **Files Modified**: (list)
- **Color Variables Used**: (e.g., var(--color-risk-high))
- **CSS Variables Added**: (list new vars added to layout.tsx)
- **Auth Layer Touched**: middleware / server component / none
- **Backend Contract Used**: (model/enum name)
- **Idempotency Applied**: yes (POST) / no (GET)
- **UI Impact**: what the user sees now
- **Result**: working / needs follow-up
```

### FrontendErrorsLog.md entry format:
```markdown
## [DATE] — [Error Summary]

- **File Affected**: path/to/file.tsx
- **Layer**: Component / Hook / Service / API / Store / Color / Auth / Middleware
- **Root Cause**: explain why it happened
- **Fix Applied**: what was changed
- **Prevention Rule**: what rule prevents recurrence
```

---

# 🚫 FS17. NO SPAGHETTI RULE — FRONTEND

Do NOT place:
- API calls inside React components
- Business logic inside UI components
- Auth security checks in client components
- Color hex values inside components, hooks, or services
- Map logic inside dashboard components
- Store writes inside service functions
- State management inside utility functions
- Feature service logic directly inside hooks

---

# 🚀 FS18. OUTPUT DISCIPLINE — FRONTEND

Produce only:
- Relevant files at the correct layer
- Type updates if shapes changed
- Color additions if new UI elements needed
- Log entries
- Minimal required supporting updates

Do NOT:
- Create unrelated components
- Expand scope to other features
- Refactor unrelated files while fixing one thing
- Add new libraries without checking Rules.md tech stack

---

# 🔒 FS19. FINAL SKILL RULE — FRONTEND

Follow in order:
1. Thesis pipeline (6 steps)
2. Layer flow (Component → Hook → Service → API)
3. Color system (CSS vars only)
4. Auth DI pattern (middleware + server components)
5. Idempotency rules (POST always gets key)
6. Backend contract (types mirror Django models/enums)
7. Logs (every change documented)

**Rules.md always wins in any conflict.**

---

# 🎯 FS20. FRONTEND DEFENSE LINE

"The CrimeWatch frontend implements a strict vertical feature architecture where every thesis pipeline step maps to a dedicated feature module, with a centralized CSS variable color system governed by MainLayout, server-side JWT middleware dependency injection, and idempotent API calls ensuring data integrity across unstable municipal network connections."

---
---
---

# ╔══════════════════════════════════════════════════════════════════╗
# ║                    PART B — BACKEND SKILLS                      ║
# ║       Python 3.11 + Django 4.2 LTS + Vertical Slice             ║
# ╚══════════════════════════════════════════════════════════════════╝

---

# 🧠 BS1. PURPOSE — BACKEND SKILLS

This section defines HOW AI agents should:
- Implement backend features step by step
- Fix backend bugs at the correct layer
- Refactor code safely without breaking architecture
- Understand the thesis pipeline and map it to Django layers
- Preserve idempotency, authentication, and risk service logic
- Avoid spaghetti coding
- Support migration, logging, and API tool discipline

Read together with `Rules.md` and `CrimeWatch_Full_Plan_v3.md` before any backend work.

---

# 🔍 BS2. THINKING MODEL — BACKEND (WHO/WHAT/WHERE/WHEN/WHY/HOW)

Before ANY action, AI MUST analyze:

- **WHO**  → Which user role triggers this? Admin or Officer?
- **WHAT** → Which thesis pipeline step? Which layer is affected?
- **WHERE** → Which exact file? (Data / Repo / Service / API / Helper)
- **WHEN** → On API call? On data save? On scheduled task? On migration?
- **WHY**  → Why is this needed? How does it serve the thesis mission?
- **HOW**  → Which layer flow? API → Service → Repository → Data?

If any answer is unclear:
- STOP — Re-read — Re-analyze — Do NOT guess

---

# 🏗️ BS3. THESIS PIPELINE MAPPING — BACKEND

```
Step 1: Incident Encoding
    → CrimeView.create() receives POST /api/crime-records/
    → IdempotencyMixin.check_key()
    → CrimeSerializer.is_valid()
    → CrimeService.report_crime()

Step 2: Geocoding
    → CrimeService.geocode_address(address_string)
    → geopy Nominatim → Location model: {address, latitude, longitude}
    → Attaches to CrimeRecord

Step 3: Crime Classification + Severity Weighting
    → CrimeSerializer validates crime_level vs CrimeLevel enum
    → CrimeService maps: GRAVE=4, LESS_GRAVE=3, LIGHT=2, SPECIAL_LAWS=1

Step 4: Risk Score Computation
    → Triggered in CrimeService after saving crime record
    → RiskService.compute_risk_scores(area)
    → Formula: Σ(frequency × weight) / normalization × 100
    → Saves: RiskScore {area, score, classification, computed_at}

Step 5: Heatmap Data Output
    → RiskView.get_heatmap_data()
    → Reads all RiskScore records
    → Returns: [{area, lat, lng, score, classification}]

Step 6: Hotspot Prediction
    → RiskService.run_predictions(time_window, crime_type_filter)
    → scikit-learn: KNN + Random Forest
    → Returns: [{area, predicted_level, confidence, time_window}]
```

---

# 🔄 BS4. FLOW UNDERSTANDING — BACKEND

### Request flow (Data IN):
```
POST /api/crime-records/
    ↓
API/Views/CrimeView.py
    ↓ IdempotencyMixin.check_key()
    ↓ CrimeSerializer.is_valid()
    ↓
Services/Implementations/CrimeService.py
    ↓ geocode_address() → geopy
    ↓ validate_crime_level()
    ↓
Repositories/Implementations/CrimeRepository.py
    ↓ CrimeRecord.objects.create()
    ↓
Data/Models/CrimeRecord.py → Database
    ↑ (back up)
CrimeService → RiskService.compute_risk_scores()
    ↑
RiskRepository → RiskScore.objects.update_or_create()
    ↑
CrimeView → IdempotencyMixin.store_key()
    ↑
CrimeSerializer → return JSON response
```

### Response flow (Data OUT):
```
GET /api/risk/heatmap/
    ↓ permission check (IsOfficer)
    ↓
RiskService.get_heatmap_data()
    ↓
CrimeRepository.get_all_risk_scores()
    ↓
RiskScore.objects.all() ← Database
    ↑ (back up)
RiskService → format heatmap points
    ↑
RiskView → return JsonResponse
```

---

# 🧩 BS5. IMPLEMENTATION SKILLS — BACKEND

When adding a new feature, follow this EXACT order:

```
STEP 1  → Data/Models/<ModelName>.py
STEP 2  → Data/Enums/ (if new enumeration needed)
STEP 3  → Register in settings.py INSTALLED_APPS (if new app)
STEP 4  → Repositories/Interfaces/I<n>Repository.py
STEP 5  → Repositories/Implementations/<n>Repository.py
STEP 6  → Services/Interfaces/I<n>Service.py
STEP 7  → Services/Implementations/<n>Service.py
STEP 8  → API/Serializers/<n>Serializer.py
STEP 9  → Helpers/permissions.py update if new role rule
STEP 10 → Helpers/idempotency.py check if POST endpoint
STEP 11 → API/Views/<n>View.py
STEP 12 → Register URL in urls.py
STEP 13 → python manage.py add_migration <n>
STEP 14 → python manage.py update_database
STEP 15 → Test via Scalar V1 + DRF browser
STEP 16 → ImplementationLogs.md + ErrorsLog.md
```

Do NOT skip steps. Do NOT start with View before Model + Repository exist.

---

# 🛠️ BS6. FIXING SKILLS — BACKEND

```
STEP 1 → Read ErrorsLog.md for similar past issues
STEP 2 → Identify which layer (Layer-to-Fix Mapping below)
STEP 3 → Read broken file + all connected files in the chain
STEP 4 → Trace the exact break — do NOT assume
STEP 5 → Fix ONLY the correct layer
STEP 6 → Verify fix does not break connected layers
STEP 7 → Retest via Scalar V1 + DRF browser
STEP 8 → Update ErrorsLog.md
STEP 9 → Update ImplementationLogs.md if behavior changed
```

### Layer-to-Fix Mapping — Backend:

| Symptom | Fix Location |
|---------|-------------|
| 400 Bad Request on valid input | `API/Serializers/<n>Serializer.py` — check field validation |
| 401 Unauthorized | `Helpers/authentication.py` + `settings.py` JWT config |
| 403 Forbidden | `Helpers/permissions.py` + View `permission_classes` |
| 404 Not Found | `urls.py` — URL pattern + View registration |
| 409 Conflict unexpected | `Helpers/idempotency.py` — key lookup logic |
| 500 Internal Server Error | Trace to Service or Repository — check exception handling |
| Duplicate records created | `Helpers/idempotency.py` — IdempotencyMixin not applied |
| Wrong data in response | `API/Serializers/` — check field mapping |
| Business rule not enforced | `Services/Implementations/` — fix at Service only |
| DB query wrong data | `Repositories/Implementations/` — check ORM filter |
| Model field missing | `Data/Models/` + generate new migration |
| Enum value rejected | `Data/Enums/` + `Serializer.validate_<field>()` |
| Risk score wrong | `Services/Implementations/RiskService.py` — check formula |
| Heatmap missing areas | `Repositories/Implementations/CrimeRepository.py` — check aggregation |
| Geocoding failing | `Services/Implementations/CrimeService.geocode_address()` |
| Prediction empty | `RiskService.run_predictions()` — ML model + feature prep |
| Migration conflict | `Migrations/` — check ordering |
| CORS blocked | `settings.py` CORS_ALLOWED_ORIGINS |
| API tools inaccessible | `API/Docs/` + `urls.py` + `settings.py` INSTALLED_APPS |

---

# 🔧 BS7. MODEL SKILL — BACKEND

### Correct model template:
```python
# Data/Models/ExampleModel.py
from django.db import models

class ExampleModel(models.Model):
    name       = models.CharField(max_length=255)
    value      = models.DecimalField(max_digits=5, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.value}"

    class Meta:
        db_table  = 'example_models'
        ordering  = ['-created_at']
        verbose_name        = 'Example Model'
        verbose_name_plural = 'Example Models'
```

### Model rules:
```
✅ Always define __str__ and Meta
✅ Use auto_now_add for created_at, auto_now for updated_at
✅ Use ForeignKey for relationships — NOT raw ID fields
✅ Use TextChoices enums for choice fields
❌ NO business logic in model methods
❌ NO property methods that make DB queries
❌ NO @staticmethod that manipulates other models
```

---

# 🔧 BS8. ENUM SKILL — BACKEND

### Correct TextChoices enum:
```python
# Data/Enums/CrimeLevel.py
from django.db import models

class CrimeLevel(models.TextChoices):
    LEVEL_1 = 'GRAVE',        'Level 1 - Grave Felony'
    LEVEL_2 = 'LESS_GRAVE',   'Level 2 - Less Grave Felony'
    LEVEL_3 = 'LIGHT',        'Level 3 - Light Felony'
    LEVEL_4 = 'SPECIAL_LAWS', 'Level 4 - Special Laws'
```

### Enum rules:
```
✅ Use Django TextChoices (not Python Enum)
✅ DB value must match frontend TypeScript enum string exactly
✅ Labels must be human-readable for DRF browsable API
❌ NEVER change existing enum values after migration — breaks existing data
❌ Only ADD new values — never rename or remove
```

---

# 🔧 BS9. REPOSITORY SKILL — BACKEND

### Interface + Implementation pattern:
```python
# Repositories/Interfaces/ICrimeRepository.py
from abc import ABC, abstractmethod

class ICrimeRepository(ABC):
    @abstractmethod
    def get_all(self): pass

    @abstractmethod
    def get_by_id(self, crime_id: int): pass

    @abstractmethod
    def filter_by_area(self, area: str): pass

    @abstractmethod
    def add(self, crime_data: dict): pass

    @abstractmethod
    def update(self, crime_id: int, crime_data: dict): pass

    @abstractmethod
    def delete(self, crime_id: int): pass
```

```python
# Repositories/Implementations/CrimeRepository.py
from Repositories.Interfaces.ICrimeRepository import ICrimeRepository
from Data.Models.CrimeRecord import CrimeRecord

class CrimeRepository(ICrimeRepository):

    def get_all(self):
        return CrimeRecord.objects.select_related('location').all()

    def get_by_id(self, crime_id: int):
        return CrimeRecord.objects.select_related('location').get(id=crime_id)

    def filter_by_area(self, area: str):
        return CrimeRecord.objects.filter(
            location__area=area
        ).select_related('location')

    def add(self, crime_data: dict):
        return CrimeRecord.objects.create(**crime_data)

    def update(self, crime_id: int, crime_data: dict):
        CrimeRecord.objects.filter(id=crime_id).update(**crime_data)
        return CrimeRecord.objects.get(id=crime_id)

    def delete(self, crime_id: int):
        CrimeRecord.objects.filter(id=crime_id).delete()
```

### Repository rules:
```
✅ Implement abstract interface methods only
✅ Use select_related() for FK joins — avoids N+1 queries
✅ Use prefetch_related() for M2M joins
✅ Return QuerySets or model instances — NOT dicts
❌ NO calculations inside repository methods
❌ NO business rules inside repository methods
❌ NO service calls from repository
❌ NO try/except at repository level — let exceptions bubble to service
```

---

# 🔧 BS10. SERVICE SKILL — BACKEND

### Correct service pattern:
```python
# Services/Interfaces/ICrimeService.py
from abc import ABC, abstractmethod

class ICrimeService(ABC):
    @abstractmethod
    def report_crime(self, crime_data: dict) -> dict: pass

    @abstractmethod
    def geocode_address(self, address: str) -> dict: pass

    @abstractmethod
    def get_crimes(self, filters: dict) -> list: pass
```

```python
# Services/Implementations/CrimeService.py
from Services.Interfaces.ICrimeService import ICrimeService
from Repositories.Implementations.CrimeRepository import CrimeRepository
from Services.Implementations.RiskService import RiskService
from geopy.geocoders import Nominatim
from Data.Models.Location import Location
from Data.Enums.CrimeLevel import CrimeLevel

class CrimeService(ICrimeService):

    def __init__(self):
        self.crime_repository = CrimeRepository()   # DI via constructor
        self.risk_service     = RiskService()
        self.geocoder         = Nominatim(user_agent='crimewatch')

    def report_crime(self, crime_data: dict) -> dict:
        # Step 1: Validate crime level
        if crime_data['crime_level'] not in CrimeLevel.values:
            raise ValueError(f"Invalid crime level: {crime_data['crime_level']}")

        # Step 2: Geocode address (Pipeline Step 2)
        location = self.geocode_address(crime_data.pop('address'))

        # Step 3: Save crime record (Pipeline Step 1 complete)
        crime_record = self.crime_repository.add({**crime_data, 'location': location})

        # Step 4: Trigger risk recomputation (Pipeline Step 4)
        self.risk_service.compute_risk_scores(area=location.area)

        return crime_record

    def geocode_address(self, address: str) -> Location:
        geo_result = self.geocoder.geocode(address)
        if not geo_result:
            raise ValueError(f"Could not geocode: {address}")
        return Location.objects.create(
            address=address,
            latitude=geo_result.latitude,
            longitude=geo_result.longitude
        )

    def get_crimes(self, filters: dict) -> list:
        return list(self.crime_repository.get_all())
```

### Service rules:
```
✅ Use constructor injection for Repository dependencies
✅ All business logic ONLY here
✅ Raise ValueError for invalid input
✅ Call Repository methods — NEVER Model.objects directly
✅ Trigger RiskService after crime creation
❌ NO Django request/response objects in service methods
❌ NO HTTP status codes in service layer
❌ NO serializer usage in service layer
❌ NO direct database queries
```

---

# 🔧 BS11. RISK SERVICE SKILL — BACKEND (FULL IMPLEMENTATION GUIDE)

```python
# Services/Implementations/RiskService.py

from Services.Interfaces.IRiskService import IRiskService
from Repositories.Implementations.CrimeRepository import CrimeRepository
from Data.Models.RiskScore import RiskScore
from Data.Enums.CrimeLevel import CrimeLevel
from django.conf import settings
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
import pandas as pd

class RiskService(IRiskService):

    # Severity weights — MUST match frontend crime-level.ts AND styles/colors/crime-level.ts
    SEVERITY_WEIGHTS = {
        CrimeLevel.LEVEL_1: 4,  # GRAVE
        CrimeLevel.LEVEL_2: 3,  # LESS_GRAVE
        CrimeLevel.LEVEL_3: 2,  # LIGHT
        CrimeLevel.LEVEL_4: 1,  # SPECIAL_LAWS
    }

    def __init__(self):
        self.crime_repository   = CrimeRepository()
        self.HIGH_THRESHOLD     = settings.RISK_HIGH_THRESHOLD      # 70
        self.MODERATE_THRESHOLD = settings.RISK_MODERATE_THRESHOLD  # 40

    # ─── Pipeline Step 4: Risk Score Computation ─────────────────────────
    def compute_risk_scores(self, area: str = None):
        """
        Compute risk score for one area or all areas.
        Formula: Σ(frequency_i × weight_i) / max_possible × 100
        Thresholds: ≥70=RED | 40-69=YELLOW | <40=GREEN
        MUST match frontend styles/colors/risk.ts thresholds.
        """
        areas = [area] if area else self._get_all_areas()

        for current_area in areas:
            crimes = self.crime_repository.filter_by_area(current_area)

            # Count crimes by level
            level_counts = {}
            for crime in crimes:
                lvl = crime.crime_level
                level_counts[lvl] = level_counts.get(lvl, 0) + 1

            # Compute weighted sum
            weighted_sum = sum(
                count * self.SEVERITY_WEIGHTS.get(lvl, 1)
                for lvl, count in level_counts.items()
            )

            # Normalize to 0-100 scale
            max_possible = max(sum(level_counts.values()) * 4, 1)
            score = min((weighted_sum / max_possible) * 100, 100)

            # Classify
            classification = self._classify(score)

            # Save or update
            RiskScore.objects.update_or_create(
                area=current_area,
                defaults={'score': round(score, 2), 'classification': classification}
            )

    def _classify(self, score: float) -> str:
        """MUST match frontend styles/colors/risk.ts thresholds."""
        if score >= self.HIGH_THRESHOLD:     return 'RED'
        elif score >= self.MODERATE_THRESHOLD: return 'YELLOW'
        else:                                  return 'GREEN'

    # ─── Pipeline Step 5: Heatmap Data Output ────────────────────────────
    def get_heatmap_data(self) -> list:
        """Return all risk scores with coordinates for heatmap rendering."""
        risk_scores = RiskScore.objects.all()
        return [
            {
                'area':           rs.area,
                'latitude':       rs.centroid_lat,
                'longitude':      rs.centroid_lng,
                'score':          float(rs.score),
                'classification': rs.classification,
                'computed_at':    rs.computed_at.isoformat(),
            }
            for rs in risk_scores
        ]

    # ─── Pipeline Step 6: Hotspot Prediction ─────────────────────────────
    def run_predictions(self, time_window_days: int = 7) -> list:
        """Train and run crime hotspot prediction model via scikit-learn."""
        crimes = list(self.crime_repository.get_all())
        if len(crimes) < 10:
            return []  # Insufficient data

        df = pd.DataFrame([{
            'latitude':        c.location.latitude,
            'longitude':       c.location.longitude,
            'hour':            c.date_time.hour,
            'day_of_week':     c.date_time.weekday(),
            'month':           c.date_time.month,
            'severity_weight': self.SEVERITY_WEIGHTS.get(c.crime_level, 1),
        } for c in crimes])

        X = df[['latitude', 'longitude', 'hour', 'day_of_week',
                'month', 'severity_weight']].values

        # Train both models — RF primary, KNN validation
        rf_model  = RandomForestClassifier(n_estimators=100, random_state=42)
        knn_model = KNeighborsClassifier(n_neighbors=5)
        # Full training includes train/test split + scoring

        return self._format_prediction_results(rf_model, df)

    # ─── Temporal Pattern Detection ──────────────────────────────────────
    def detect_temporal_patterns(self) -> dict:
        """Analyze peak hours, day-of-week, seasonal trends (feeds analytics endpoints)."""
        crimes = list(self.crime_repository.get_all())
        df = pd.DataFrame([{
            'hour':        c.date_time.hour,
            'day_of_week': c.date_time.weekday(),
            'month':       c.date_time.month,
        } for c in crimes])

        return {
            'peak_hours': df['hour'].value_counts().to_dict(),
            'peak_days':  df['day_of_week'].value_counts().to_dict(),
            'seasonal':   df['month'].value_counts().to_dict(),
        }

    def _get_all_areas(self) -> list:
        return list(RiskScore.objects.values_list('area', flat=True).distinct())
```

---

# 🔧 BS12. API VIEW SKILL — BACKEND

### Correct view pattern:
```python
# API/Views/CrimeView.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from Helpers.idempotency import IdempotencyMixin
from Helpers.permissions import IsOfficer
from Services.Implementations.CrimeService import CrimeService
from API.Serializers.CrimeSerializer import CrimeSerializer

class CrimeListCreateView(IdempotencyMixin, APIView):
    permission_classes = [IsOfficer]
    crime_service = CrimeService()

    def get(self, request):
        # Delegate ALL logic to service — no logic in view
        crimes = self.crime_service.get_crimes(filters=request.query_params)
        serializer = CrimeSerializer(crimes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        # Step 1: Check idempotency
        idempotency_key = request.headers.get('Idempotency-Key')
        cached = self.check_idempotency_key(idempotency_key)
        if cached:
            return Response(cached['response'], status=cached['status_code'])

        # Step 2: Validate input via Serializer
        serializer = CrimeSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Step 3: Delegate to service
        try:
            crime = self.crime_service.report_crime(serializer.validated_data)
            response_data = CrimeSerializer(crime).data

            # Step 4: Store idempotency key
            self.store_idempotency_key(idempotency_key, response_data, 201)

            return Response(response_data, status=status.HTTP_201_CREATED)

        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)
```

### View rules:
```
✅ Apply IdempotencyMixin to ALL POST views
✅ Apply permission_classes on every view
✅ Use Serializer for input validation
✅ Delegate ALL logic to Service layer
✅ Handle ValueError → 400 | Use DRF status constants
❌ NO business logic in view methods
❌ NO Model.objects queries in view methods
❌ NO manual JWT decoding in views
❌ NO direct database manipulation in views
```

---

# 🔧 BS13. SERIALIZER SKILL — BACKEND

### Correct serializer pattern:
```python
# API/Serializers/CrimeSerializer.py
from rest_framework import serializers
from Data.Models.CrimeRecord import CrimeRecord
from Data.Models.Location import Location
from Data.Enums.CrimeLevel import CrimeLevel

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Location
        fields = ['address', 'latitude', 'longitude']

class CrimeSerializer(serializers.ModelSerializer):
    location = LocationSerializer(read_only=True)
    address  = serializers.CharField(write_only=True)  # triggers geocoding in service

    class Meta:
        model  = CrimeRecord
        fields = ['id', 'crime_type', 'crime_level', 'date_time',
                  'location', 'address', 'officer', 'status', 'created_at']
        read_only_fields = ['id', 'created_at', 'location']

    def validate_crime_level(self, value):
        if value not in CrimeLevel.values:
            raise serializers.ValidationError(
                f"Invalid. Must be one of: {CrimeLevel.values}"
            )
        return value

    def validate_date_time(self, value):
        from django.utils import timezone
        if value > timezone.now():
            raise serializers.ValidationError("Date/time cannot be in the future.")
        return value
```

### Serializer rules:
```
✅ Always use ModelSerializer
✅ password: write_only=True (never in responses)
✅ Nested serializers for related models
✅ Validate enum values explicitly in validate_<field>()
✅ Serializers ONLY in API/Serializers/ folder
```

---

# 🔧 BS14. IDEMPOTENCY SKILL — BACKEND

### IdempotencyMixin implementation:
```python
# Helpers/idempotency.py
from Data.Models.IdempotencyKey import IdempotencyKey
from django.utils import timezone
from datetime import timedelta

class IdempotencyMixin:
    EXPIRY_HOURS = 24

    def check_idempotency_key(self, key: str) -> dict | None:
        """Returns cached response if key exists and not expired."""
        if not key:
            return None
        try:
            record = IdempotencyKey.objects.get(
                key=key,
                expires_at__gt=timezone.now()
            )
            return {'response': record.response_body, 'status_code': record.status_code}
        except IdempotencyKey.DoesNotExist:
            return None

    def store_idempotency_key(self, key: str, response_data: dict, status_code: int) -> None:
        """Stores key and response for future duplicate detection."""
        if not key:
            return
        IdempotencyKey.objects.update_or_create(
            key=key,
            defaults={
                'response_body': response_data,
                'status_code':   status_code,
                'expires_at':    timezone.now() + timedelta(hours=self.EXPIRY_HOURS)
            }
        )
```

### When to apply:
```python
# ✅ All POST views
class CrimeListCreateView(IdempotencyMixin, APIView): ...
class UserCreateView(IdempotencyMixin, APIView): ...
class ReportGenerateView(IdempotencyMixin, APIView): ...

# ❌ Not needed on GET/PUT/DELETE
class CrimeDetailView(APIView): ...
```

---

# 🔧 BS15. AUTHENTICATION SKILL — BACKEND

### JWT settings.py:
```python
from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME':    timedelta(minutes=config('JWT_ACCESS_TOKEN_LIFETIME', default=60, cast=int)),
    'REFRESH_TOKEN_LIFETIME':   timedelta(minutes=config('JWT_REFRESH_TOKEN_LIFETIME', default=1440, cast=int)),
    'ROTATE_REFRESH_TOKENS':    True,
    'BLACKLIST_AFTER_ROTATION': True,
    'ALGORITHM':                'HS256',
    'SIGNING_KEY':              config('SECRET_KEY'),
    'AUTH_HEADER_TYPES':        ('Bearer',),
}
```

### Helpers/authentication.py:
```python
from rest_framework_simplejwt.tokens import RefreshToken
from Data.Models.User import User

def generate_tokens(user: User) -> dict:
    refresh = RefreshToken.for_user(user)
    refresh['role']     = user.role
    refresh['username'] = user.username
    return {
        'access':  str(refresh.access_token),
        'refresh': str(refresh),
        'role':    user.role,
    }

def verify_credentials(username: str, password: str) -> User | None:
    try:
        user = User.objects.get(username=username)
        if user.check_password(password) and user.is_active:
            return user
        return None
    except User.DoesNotExist:
        return None
```

---

# 🌐 BS16. API TOOLS SKILL — BACKEND

### Before writing any View, ALWAYS:
```
1. Plan: method, URL, request body, response shape
2. After implementation → verify schema in Scalar V1
3. Use DRF browser to manually POST/GET and verify behavior
```

### Scalar V1 URL registration:
```python
# urls.py
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('api/schema/',       SpectacularAPIView.as_view(),    name='schema'),
    path('api/scalar/v1',     SpectacularSwaggerView.as_view(url_name='schema'), name='scalar-v1'),
    path('api/django/rest/api/', include(router.urls)),
]
```

### Annotate Views for Scalar V1 schema:
```python
from drf_spectacular.utils import extend_schema, OpenApiParameter

@extend_schema(
    summary="Create a crime record",
    description="Submit new crime incident. Requires Idempotency-Key header.",
    request=CrimeSerializer,
    responses={201: CrimeSerializer, 400: 'Validation error', 409: 'Duplicate'},
    parameters=[OpenApiParameter(name='Idempotency-Key', location='header', required=True)]
)
def post(self, request): ...
```

---

# 🗄️ BS17. MIGRATION SKILL — BACKEND

### Workflow:
```bash
# 1. After model change
python manage.py add_migration <descriptive_name>

# 2. Review generated migration in Migrations/

# 3. Apply
python manage.py update_database

# 4. Verify
python manage.py check

# 5. Log in ImplementationLogs.md
```

### Rules:
```
✅ ALWAYS generate migration after model change
✅ ALWAYS apply before testing
✅ Give migrations descriptive names
✅ Review auto-generated migration before applying
❌ NEVER delete migration files
❌ NEVER squash without alignment
❌ NEVER modify model without running migration
```

---

# 📄 BS18. REQUIRED LOGGING SKILL — BACKEND

### ImplementationLogs.md entry format:
```markdown
## [DATE] — [Feature Name]

- **Pipeline Step**: Step X (or N/A)
- **Layer Modified**: Data / Repository / Service / API / Helper / Management
- **Files Created**: (list)
- **Files Modified**: (list)
- **Models Affected**: (list)
- **Enums Affected**: (list if changed)
- **Idempotency Applied**: yes (endpoint) / no
- **API Endpoints Added/Modified**: METHOD /api/path/ — description
- **Serializers Modified**: (list)
- **Migration Generated**: yes (name) / no
- **Risk Logic Changed**: yes (describe) / no
- **Frontend Contract Impact**: (list type changes needed in frontend)
- **Tested Via**: Scalar V1 / DRF Browser / Unit Test
- **Result**: working / needs follow-up
```

### ErrorsLog.md entry format:
```markdown
## [DATE] — [Error Summary]

- **File Affected**: Backend/path/to/file.py
- **Layer**: Data / Repository / Service / API / Helper / Management
- **Root Cause**: what went wrong and why
- **Fix Applied**: what was changed
- **Prevention Rule**: what rule prevents recurrence
```

---

# 🚫 BS19. NO SPAGHETTI RULE — BACKEND

Do NOT place:
- Database queries inside API Views
- Business calculations inside Repositories
- ORM queries inside Service methods (use Repository)
- HTTP logic inside Service methods
- Django request objects inside Service methods
- Serializer logic inside View business logic
- Auth logic inside Model methods
- Role checks inside Repository methods
- Idempotency logic inside Service methods (belongs in Helper + View)

---

# 🚀 BS20. OUTPUT DISCIPLINE — BACKEND

Produce only:
- Relevant files at the correct layer
- Matching serializer updates if model shapes change
- Migration if models changed
- Log entries
- Minimal required supporting updates

Do NOT:
- Create unrelated models mid-feature
- Expand scope to other features
- Refactor unrelated files while fixing one thing
- Add new packages without checking Rules.md tech stack
- Change risk thresholds without frontend alignment notification

---

# 🔒 BS21. FINAL SKILL RULE — BACKEND

Follow in order:
1. Thesis pipeline (6 steps)
2. Layer flow (API → Service → Repository → Data)
3. Idempotency (POST always gets Mixin)
4. Risk service (formula + thresholds are fixed)
5. Auth (JWT only, permission classes on all views)
6. Migration (model change = migration required)
7. API tools (Scalar V1 + DRF browser always working)
8. Logs (every change documented)

**Rules.md always wins in any conflict.**

---

# 🎯 BS22. BACKEND DEFENSE LINE

"The CrimeWatch backend implements a strict Vertical Slice Architecture in Django REST Framework where every thesis pipeline step maps to a dedicated service, with idempotency-protected POST endpoints preventing duplicate records from unstable municipal connections, a scikit-learn prediction engine for hotspot forecasting, and documentation via Scalar V1 and the DRF browsable API."

---
---

# ╔══════════════════════════════════════════════════════════════════╗
# ║               SYSTEM-WIDE DEFENSE LINES                         ║
# ╚══════════════════════════════════════════════════════════════════╝

**Frontend**: "The CrimeWatch frontend uses a centralized CSS variable theme system injected at MainLayout, server-side JWT middleware DI, vertical feature architecture, and idempotent API calls ensuring data integrity across unstable municipal police station connections."

**Backend**: "The Django Vertical Slice backend processes crime incidents through API → Service → Repository layers, computing severity-weighted risk scores and heatmap classifications that drive the frontend's geospatial intelligence dashboards, protected by idempotent endpoints documented via Scalar V1."

**System**: "CrimeWatch is a full-stack geospatial crime intelligence platform for Philippine municipal police stations — combining structured incident encoding, automated geocoding, heatmap-based risk visualization, and machine learning hotspot prediction into a unified decision-support system built on clean, layered, and maintainable architecture."

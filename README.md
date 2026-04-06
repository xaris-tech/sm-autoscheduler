# Production Crew Scheduler

Automated crew scheduling system replacing manual Excel workflows with a rule-enforced, AI-assisted platform.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Web Frontend | Next.js 15 (React 19) |
| Backend API | FastAPI (Python) |
| Database | Supabase (PostgreSQL) |
| Auth | Supabase Auth + RLS |
| Design System | Tactical Brutalism (see stitch/) |

## Project Structure

```
├── supabase/          # Database schema + migrations
│   └── schema.sql     # All tables, enums, RLS policies
├── api/               # FastAPI backend
│   ├── app/
│   │   ├── api/       # Route handlers (crew, events, schedules, auth, rules, availability)
│   │   ├── core/      # Config, database client, security
│   │   ├── models/    # ORM models
│   │   └── schemas/   # Pydantic schemas
│   └── requirements.txt
├── web/               # Next.js admin panel
│   └── src/
│       ├── app/       # App router pages
│       ├── components/# Sidebar, ScheduleGrid, TopBar, ConflictHUD, EventDrawer
│       └── lib/       # Supabase clients
└── stitch/            # UI design references
```

## Getting Started

### 1. Supabase Setup
```bash
# Create a Supabase project at https://supabase.com
# Run supabase/schema.sql in the SQL Editor
```

### 2. Backend
```bash
cd api
cp .env.example .env
# Fill in your Supabase credentials and JWT secret
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 3. Web Admin
```bash
cd web
cp .env.example .env.local
# Fill in your Supabase URL and anon key
npm install
npm run dev
```

## Environment Variables

### API (.env)
```
SUPABASE_URL=
SUPABASE_KEY=
SUPABASE_SERVICE_KEY=
JWT_SECRET=
GEMINI_API_KEY=
```

### Web (.env.local)
```
NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_ANON_KEY=
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Development Phases

- [x] **Phase 1: Foundation** — Supabase schema, FastAPI scaffold, Next.js admin shell
- [ ] **Phase 2: Scheduling Engine** — Constraint solver, schedule generation, conflict detection
- [ ] **Phase 3: AI + Export** — Gemini Flash integration, Excel/PDF export
- [ ] **Phase 4: Mobile App** — Flutter app with auth, schedule view, push notifications

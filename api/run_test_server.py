"""
Test server with mock Supabase and seeded data.
Run: python3 run_test_server.py
Then visit: http://localhost:8001/docs for Swagger UI
"""
import sys
import os

# Patch the database module BEFORE any imports that use it
class FakeSupabaseClient:
    """Minimal fake that satisfies the import but gets replaced after."""
    pass

fake_module = type(sys)('app.core.database')
fake_module.supabase = None  # placeholder, set after mock_supabase loads
sys.modules['app.core.database'] = fake_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from datetime import datetime

# Now load mock and patch
from app.core.mock_supabase import mock_supabase
fake_module.supabase = mock_supabase

# Patch config
import app.core.config
app.core.config.settings.JWT_SECRET = "test-jwt-secret-for-development-only"

from app.api import auth, crew, events, schedules, availability, rules, scheduling
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt

app = FastAPI(title="Production Crew Scheduler (Mock)", version="1.0.0-test")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer()

async def mock_admin(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, "test-jwt-secret-for-development-only", algorithms=["HS256"])
        if payload.get("role") != "admin":
            raise HTTPException(status_code=403, detail="Admin access required")
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")


async def mock_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, "test-jwt-secret-for-development-only", algorithms=["HS256"])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")


@app.get("/health")
async def health_check():
    return {"status": "ok", "version": "1.0.0-test", "mode": "mock"}


@app.post("/auth/test-login")
async def test_login():
    token = jwt.encode({"sub": "admin-1", "role": "admin", "email": "admin@test.com"}, "test-jwt-secret-for-development-only", algorithm="HS256")
    return {"access_token": token, "token_type": "bearer", "user": {"id": "admin-1", "role": "admin", "email": "admin@test.com"}}


def seed_data():
    db = mock_supabase.db

    db["rules_config"] = [
        {"id": "rule-1", "key": "REST_WINDOW", "value": {"hours": 12}, "description": "Minimum hours between two duties", "updated_at": datetime.utcnow().isoformat()},
        {"id": "rule-2", "key": "CONSECUTIVE_DUTY_LIMIT", "value": {"max_duties": 5, "rolling_days": 7}, "description": "Max duties in rolling window", "updated_at": datetime.utcnow().isoformat()},
        {"id": "rule-3", "key": "LOCATION_PRIORITY_ENABLED", "value": {"enabled": True}, "description": "Prefer main crew for their location", "updated_at": datetime.utcnow().isoformat()},
        {"id": "rule-4", "key": "EVENT_PRIORITY_ENABLED", "value": {"enabled": True}, "description": "Major events draw from top crew first", "updated_at": datetime.utcnow().isoformat()},
        {"id": "rule-5", "key": "FALLBACK_CASCADE", "value": {"enabled": True}, "description": "Main -> Secondary -> Flag for review", "updated_at": datetime.utcnow().isoformat()},
    ]

    db["crew_members"] = [
        {"id": "crew-1", "name": "Sarah Chen", "email": "sarah@test.com", "phone": "555-0101", "roles": ["Camera", "Lead Camera"], "location_priority": "main", "status": "active", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
        {"id": "crew-2", "name": "Marcus Thorne", "email": "marcus@test.com", "phone": "555-0102", "roles": ["Camera", "Steadicam"], "location_priority": "main", "status": "active", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
        {"id": "crew-3", "name": "Alex Lowe", "email": "alex@test.com", "phone": "555-0103", "roles": ["Audio", "Mixer"], "location_priority": "main", "status": "active", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
        {"id": "crew-4", "name": "Jameson Vane", "email": "jameson@test.com", "phone": "555-0104", "roles": ["Lighting", "Gaffer"], "location_priority": "secondary", "status": "active", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
        {"id": "crew-5", "name": "Leo Banks", "email": "leo@test.com", "phone": "555-0105", "roles": ["Camera"], "location_priority": "secondary", "status": "active", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
    ]

    db["events"] = [
        {"id": "evt-1", "name": "Summer Series Finale 2024", "date": "2025-05-15", "start_time": "08:00:00", "end_time": "23:30:00", "location": "Main Stage - Grand Arena", "type": "major", "required_roles": {"Camera": 2, "Audio": 1, "Lighting": 1}, "notes": "Big event", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
        {"id": "evt-2", "name": "Weekly Standup Recording", "date": "2025-05-16", "start_time": "09:00:00", "end_time": "11:00:00", "location": "Studio B", "type": "minor", "required_roles": {"Camera": 1, "Audio": 1}, "notes": "", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
        {"id": "evt-3", "name": "Product Launch Stream", "date": "2025-05-17", "start_time": "14:00:00", "end_time": "18:00:00", "location": "Main Stage", "type": "major", "required_roles": {"Camera": 2, "Audio": 1, "Lighting": 1}, "notes": "", "created_at": datetime.utcnow().isoformat(), "updated_at": datetime.utcnow().isoformat()},
    ]

    db["availability"] = [
        {"id": "avail-1", "crew_member_id": "crew-3", "blackout_date": "2025-05-15", "reason": "Vacation", "created_at": datetime.utcnow().isoformat()},
    ]

    db["schedules"] = []
    db["audit_log"] = []


app.include_router(crew.router, prefix="/api/v1", dependencies=[Depends(mock_admin)])
app.include_router(events.router, prefix="/api/v1", dependencies=[Depends(mock_admin)])
app.include_router(schedules.router, prefix="/api/v1")
app.include_router(availability.router, prefix="/api/v1", dependencies=[Depends(mock_admin)])
app.include_router(rules.router, prefix="/api/v1", dependencies=[Depends(mock_admin)])
app.include_router(scheduling.router, prefix="/api/v1", dependencies=[Depends(mock_admin)])

seed_data()

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("  Production Crew Scheduler - TEST MODE")
    print("="*60)
    print("  API:        http://localhost:8001")
    print("  Swagger UI: http://localhost:8001/docs")
    print("  Health:     http://localhost:8001/health")
    print("  Test Login: POST http://localhost:8001/auth/test-login")
    print("="*60)
    print("\n  Seeded data:")
    print(f"    - {len(mock_supabase.db['crew_members'])} crew members")
    print(f"    - {len(mock_supabase.db['events'])} events")
    print(f"    - {len(mock_supabase.db['rules_config'])} rules")
    print(f"    - {len(mock_supabase.db['availability'])} blackout dates")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=False)

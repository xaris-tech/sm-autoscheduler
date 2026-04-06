"""
Seed mock database with test data.
Run after starting the test server to populate data.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.mock_supabase import mock_supabase
from datetime import date, time

def seed():
    db = mock_supabase.db

    # Seed rules_config
    db["rules_config"] = [
        {"id": "rule-1", "key": "REST_WINDOW", "value": {"hours": 12}, "description": "Minimum hours between two duties", "updated_at": "2024-01-01T00:00:00"},
        {"id": "rule-2", "key": "CONSECUTIVE_DUTY_LIMIT", "value": {"max_duties": 5, "rolling_days": 7}, "description": "Max duties in rolling window", "updated_at": "2024-01-01T00:00:00"},
        {"id": "rule-3", "key": "LOCATION_PRIORITY_ENABLED", "value": {"enabled": True}, "description": "Prefer main crew for their location", "updated_at": "2024-01-01T00:00:00"},
        {"id": "rule-4", "key": "EVENT_PRIORITY_ENABLED", "value": {"enabled": True}, "description": "Major events draw from top crew first", "updated_at": "2024-01-01T00:00:00"},
        {"id": "rule-5", "key": "FALLBACK_CASCADE", "value": {"enabled": True}, "description": "Main -> Secondary -> Flag for review", "updated_at": "2024-01-01T00:00:00"},
    ]

    # Seed crew_members
    db["crew_members"] = [
        {"id": "crew-1", "name": "Sarah Chen", "email": "sarah@test.com", "phone": "555-0101", "roles": ["Camera", "Lead Camera"], "location_priority": "main", "status": "active", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
        {"id": "crew-2", "name": "Marcus Thorne", "email": "marcus@test.com", "phone": "555-0102", "roles": ["Camera", "Steadicam"], "location_priority": "main", "status": "active", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
        {"id": "crew-3", "name": "Alex Lowe", "email": "alex@test.com", "phone": "555-0103", "roles": ["Audio", "Mixer"], "location_priority": "main", "status": "active", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
        {"id": "crew-4", "name": "Jameson Vane", "email": "jameson@test.com", "phone": "555-0104", "roles": ["Lighting", "Gaffer"], "location_priority": "secondary", "status": "active", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
        {"id": "crew-5", "name": "Leo Banks", "email": "leo@test.com", "phone": "555-0105", "roles": ["Camera"], "location_priority": "secondary", "status": "active", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
    ]

    # Seed events
    db["events"] = [
        {"id": "evt-1", "name": "Summer Series Finale 2024", "date": "2025-05-15", "start_time": "08:00:00", "end_time": "23:30:00", "location": "Main Stage - Grand Arena", "type": "major", "required_roles": {"Camera": 2, "Audio": 1, "Lighting": 1}, "notes": "Big event", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
        {"id": "evt-2", "name": "Weekly Standup Recording", "date": "2025-05-16", "start_time": "09:00:00", "end_time": "11:00:00", "location": "Studio B", "type": "minor", "required_roles": {"Camera": 1, "Audio": 1}, "notes": "", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
        {"id": "evt-3", "name": "Product Launch Stream", "date": "2025-05-17", "start_time": "14:00:00", "end_time": "18:00:00", "location": "Main Stage", "type": "major", "required_roles": {"Camera": 2, "Audio": 1, "Lighting": 1}, "notes": "", "created_at": "2024-01-01T00:00:00", "updated_at": "2024-01-01T00:00:00"},
    ]

    # Seed availability (blackouts)
    db["availability"] = [
        {"id": "avail-1", "crew_member_id": "crew-3", "blackout_date": "2025-05-15", "reason": "Vacation", "created_at": "2024-01-01T00:00:00"},
    ]

    db["schedules"] = []
    db["audit_log"] = []

    print("Mock database seeded with:")
    print(f"  - {len(db['crew_members'])} crew members")
    print(f"  - {len(db['events'])} events")
    print(f"  - {len(db['rules_config'])} rules")
    print(f"  - {len(db['availability'])} blackout dates")
    print(f"  - {len(db['schedules'])} schedules")


if __name__ == "__main__":
    seed()
    print("\nSeed complete! The mock database is ready for testing.")

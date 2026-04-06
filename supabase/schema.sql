-- Production Crew Scheduler - Supabase Schema
-- Phase 1: Foundation

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================
-- ENUMS
-- ============================================
CREATE TYPE crew_status AS ENUM ('active', 'inactive');
CREATE TYPE location_priority AS ENUM ('main', 'secondary');
CREATE TYPE event_type AS ENUM ('major', 'minor');
CREATE TYPE schedule_status AS ENUM ('draft', 'published', 'archived');
CREATE TYPE audit_action AS ENUM ('create', 'update', 'delete', 'ai_accept', 'manual_override');

-- ============================================
-- CREW MEMBERS
-- ============================================
CREATE TABLE crew_members (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT,
    roles TEXT[] NOT NULL DEFAULT '{}',
    location_priority location_priority NOT NULL DEFAULT 'main',
    status crew_status NOT NULL DEFAULT 'active',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_crew_members_status ON crew_members(status);
CREATE INDEX idx_crew_members_roles ON crew_members USING GIN(roles);

-- ============================================
-- EVENTS
-- ============================================
CREATE TABLE events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    location TEXT NOT NULL,
    type event_type NOT NULL DEFAULT 'minor',
    required_roles JSONB NOT NULL DEFAULT '{}',
    notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_events_date ON events(date);
CREATE INDEX idx_events_type ON events(type);

-- ============================================
-- SCHEDULES
-- ============================================
CREATE TABLE schedules (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    event_id UUID NOT NULL REFERENCES events(id) ON DELETE CASCADE,
    crew_member_id UUID NOT NULL REFERENCES crew_members(id) ON DELETE CASCADE,
    role TEXT NOT NULL,
    status schedule_status NOT NULL DEFAULT 'draft',
    created_by UUID,
    notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(event_id, crew_member_id, role)
);

CREATE INDEX idx_schedules_event ON schedules(event_id);
CREATE INDEX idx_schedules_crew ON schedules(crew_member_id);
CREATE INDEX idx_schedules_status ON schedules(status);

-- ============================================
-- AVAILABILITY (Blackouts)
-- ============================================
CREATE TABLE availability (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    crew_member_id UUID NOT NULL REFERENCES crew_members(id) ON DELETE CASCADE,
    blackout_date DATE NOT NULL,
    reason TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(crew_member_id, blackout_date)
);

CREATE INDEX idx_availability_crew ON availability(crew_member_id);
CREATE INDEX idx_availability_date ON availability(blackout_date);

-- ============================================
-- RULES CONFIG
-- ============================================
CREATE TABLE rules_config (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    key TEXT UNIQUE NOT NULL,
    value JSONB NOT NULL,
    description TEXT,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Seed default rules
INSERT INTO rules_config (key, value, description) VALUES
    ('REST_WINDOW', '{"hours": 12}', 'Minimum hours between two duties'),
    ('CONSECUTIVE_DUTY_LIMIT', '{"max_duties": 5, "rolling_days": 7}', 'Max duties in rolling window'),
    ('LOCATION_PRIORITY_ENABLED', '{"enabled": true}', 'Prefer main crew for their location'),
    ('EVENT_PRIORITY_ENABLED', '{"enabled": true}', 'Major events draw from top crew first'),
    ('FALLBACK_CASCADE', '{"enabled": true}', 'Main -> Secondary -> Flag for review');

-- ============================================
-- AUDIT LOG
-- ============================================
CREATE TABLE audit_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    table_name TEXT NOT NULL,
    record_id UUID NOT NULL,
    action audit_action NOT NULL,
    before JSONB,
    after JSONB,
    changed_by UUID,
    changed_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_audit_log_table ON audit_log(table_name);
CREATE INDEX idx_audit_log_record ON audit_log(record_id);
CREATE INDEX idx_audit_log_changed_at ON audit_log(changed_at);

-- ============================================
-- UPDATED_AT TRIGGER FUNCTION
-- ============================================
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_crew_members_updated_at BEFORE UPDATE ON crew_members
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_events_updated_at BEFORE UPDATE ON events
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_schedules_updated_at BEFORE UPDATE ON schedules
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_rules_config_updated_at BEFORE UPDATE ON rules_config
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- RLS POLICIES
-- ============================================
ALTER TABLE crew_members ENABLE ROW LEVEL SECURITY;
ALTER TABLE events ENABLE ROW LEVEL SECURITY;
ALTER TABLE schedules ENABLE ROW LEVEL SECURITY;
ALTER TABLE availability ENABLE ROW LEVEL SECURITY;
ALTER TABLE rules_config ENABLE ROW LEVEL SECURITY;
ALTER TABLE audit_log ENABLE ROW LEVEL SECURITY;

-- Admin policies (full access)
CREATE POLICY "Admins have full access to crew_members" ON crew_members
    FOR ALL USING (auth.jwt() ->> 'role' = 'admin');

CREATE POLICY "Admins have full access to events" ON events
    FOR ALL USING (auth.jwt() ->> 'role' = 'admin');

CREATE POLICY "Admins have full access to schedules" ON schedules
    FOR ALL USING (auth.jwt() ->> 'role' = 'admin');

CREATE POLICY "Admins have full access to availability" ON availability
    FOR ALL USING (auth.jwt() ->> 'role' = 'admin');

CREATE POLICY "Admins have full access to rules_config" ON rules_config
    FOR ALL USING (auth.jwt() ->> 'role' = 'admin');

CREATE POLICY "Admins have full access to audit_log" ON audit_log
    FOR ALL USING (auth.jwt() ->> 'role' = 'admin');

-- Crew policies (read-only, own data only)
CREATE POLICY "Crew can view own schedule" ON schedules
    FOR SELECT USING (
        auth.uid() = crew_member_id
        AND status = 'published'
    );

CREATE POLICY "Crew can view own availability" ON availability
    FOR SELECT USING (auth.uid() = crew_member_id);

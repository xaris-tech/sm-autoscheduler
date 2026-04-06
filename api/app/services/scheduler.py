from datetime import datetime, timedelta, date, time
from typing import List, Dict, Any, Optional, Tuple
from uuid import UUID

from app.core.database import supabase


def get_rules_config() -> Dict[str, Any]:
    result = supabase.table("rules_config").select("*").execute()
    return {item["key"]: item["value"] for item in result.data}


def get_crew_members(active_only: bool = True) -> List[Dict]:
    query = supabase.table("crew_members").select("*")
    if active_only:
        query = query.eq("status", "active")
    result = query.execute()
    return result.data


def get_events_for_month(year: int, month: int) -> List[Dict]:
    start_date = date(year, month, 1)
    if month == 12:
        end_date = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        end_date = date(year, month + 1, 1) - timedelta(days=1)

    result = supabase.table("events").select("*").gte("date", str(start_date)).lte("date", str(end_date)).order("date").execute()
    return result.data


def get_availability_for_month(crew_ids: List[str], year: int, month: int) -> Dict[str, List[date]]:
    start_date = date(year, month, 1)
    if month == 12:
        end_date = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        end_date = date(year, month + 1, 1) - timedelta(days=1)

    availability: Dict[str, List[date]] = {cid: [] for cid in crew_ids}
    for crew_id in crew_ids:
        result = supabase.table("availability").select("*").eq("crew_member_id", crew_id).gte("blackout_date", str(start_date)).lte("blackout_date", str(end_date)).execute()
        availability[crew_id] = [date.fromisoformat(r["blackout_date"]) for r in result.data]
    return availability


def get_existing_schedules_for_month(year: int, month: int) -> List[Dict]:
    start_date = date(year, month, 1)
    if month == 12:
        end_date = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        end_date = date(year, month + 1, 1) - timedelta(days=1)

    result = (
        supabase.table("schedules")
        .select("*, events!inner(date)")
        .gte("events.date", str(start_date))
        .lte("events.date", str(end_date))
        .execute()
    )
    return result.data


def get_duty_history(crew_member_id: str, from_date: date, days_back: int = 7) -> List[Dict]:
    lookback = from_date - timedelta(days=days_back)
    result = (
        supabase.table("schedules")
        .select("*, events!inner(date, start_time, end_time)")
        .eq("crew_member_id", crew_member_id)
        .gte("events.date", str(lookback))
        .lte("events.date", str(from_date))
        .execute()
    )
    return result.data


def get_schedule_count_for_window(crew_member_id: str, from_date: date, rolling_days: int) -> int:
    window_start = from_date - timedelta(days=rolling_days)
    result = (
        supabase.table("schedules")
        .select("*, events!inner(date)")
        .eq("crew_member_id", crew_member_id)
        .gte("events.date", str(window_start))
        .lte("events.date", str(from_date))
        .execute()
    )
    return len(result.data)


def check_rest_window_violation(
    crew_member_id: str,
    event_date: date,
    event_start: time,
    rest_hours: int,
    existing_schedules: List[Dict],
    all_events: Dict[str, Dict],
) -> bool:
    event_datetime = datetime.combine(event_date, event_start)
    min_gap = timedelta(hours=rest_hours)

    for sched in existing_schedules:
        if sched["crew_member_id"] != crew_member_id:
            continue
        evt = all_events.get(sched["event_id"])
        if not evt:
            continue

        prev_end = datetime.combine(date.fromisoformat(evt["date"]), time.fromisoformat(evt["end_time"]))
        next_start = datetime.combine(date.fromisoformat(evt["date"]), time.fromisoformat(evt["start_time"]))

        if abs((event_datetime - prev_end).total_seconds()) < min_gap.total_seconds():
            return True
        if abs((next_start - event_datetime).total_seconds()) < min_gap.total_seconds():
            return True

    return False


def check_role_match(crew_roles: List[str], required_role: str) -> bool:
    return required_role in crew_roles


def check_availability(crew_member_id: str, event_date: date, availability_map: Dict[str, List[date]]) -> bool:
    blackouts = availability_map.get(crew_member_id, [])
    return event_date not in blackouts


def score_crew_candidate(
    crew: Dict,
    event: Dict,
    availability_map: Dict[str, List[date]],
    existing_schedules: List[Dict],
    all_events: Dict[str, Dict],
    rules: Dict[str, Any],
) -> Tuple[bool, float]:
    event_date = date.fromisoformat(event["date"])
    crew_id = crew["id"]
    rest_hours = rules.get("REST_WINDOW", {}).get("hours", 12)
    max_duties = rules.get("CONSECUTIVE_DUTY_LIMIT", {}).get("max_duties", 5)
    rolling_days = rules.get("CONSECUTIVE_DUTY_LIMIT", {}).get("rolling_days", 7)

    if not check_role_match(crew["roles"], event.get("role_needed", "")):
        return False, 0

    if not check_availability(crew_id, event_date, availability_map):
        return False, 0

    if check_rest_window_violation(crew_id, event_date, time.fromisoformat(event["start_time"]), rest_hours, existing_schedules, all_events):
        return False, 0

    duty_count = get_schedule_count_for_window(crew_id, event_date, rolling_days)
    if duty_count >= max_duties:
        return False, 0

    score = 0.0

    if crew["location_priority"] == "main":
        score += 10
    else:
        score += 5

    if event["type"] == "major":
        if crew["location_priority"] == "main":
            score += 20
        else:
            score += 8
    else:
        score += 3

    current_duties = sum(1 for s in existing_schedules if s["crew_member_id"] == crew_id)
    score -= current_duties * 2

    return True, score


def generate_schedule(year: int, month: int, admin_user_id: Optional[str] = None) -> Dict[str, Any]:
    rules = get_rules_config()
    crew_list = get_crew_members(active_only=True)
    events = get_events_for_month(year, month)

    if not events:
        return {"status": "no_events", "created": 0, "flagged": 0, "message": "No events found for this month"}

    crew_ids = [c["id"] for c in crew_list]
    availability_map = get_availability_for_month(crew_ids, year, month)
    existing_schedules = get_existing_schedules_for_month(year, month)

    all_events_map = {e["id"]: e for e in events}
    for sched in existing_schedules:
        evt = all_events_map.get(sched["event_id"])
        if evt:
            all_events_map[sched["event_id"]] = {**evt}

    created = 0
    flagged = []

    sorted_events = sorted(events, key=lambda e: (0 if e["type"] == "major" else 1, e["date"]))

    for event in sorted_events:
        event_date = date.fromisoformat(event["date"])
        required_roles = event.get("required_roles", {})

        if isinstance(required_roles, str):
            import json
            try:
                required_roles = json.loads(required_roles)
            except:
                required_roles = {}

        for role, count in required_roles.items():
            assigned_count = sum(
                1 for s in existing_schedules
                if s["event_id"] == event["id"] and s["role"] == role
            )

            while assigned_count < count:
                best_candidate = None
                best_score = -1

                for crew in crew_list:
                    event_with_role = {**event, "role_needed": role}
                    is_valid, score = score_crew_candidate(
                        crew, event_with_role, availability_map,
                        existing_schedules, all_events_map, rules
                    )
                    if is_valid and score > best_score:
                        best_score = score
                        best_candidate = crew

                if best_candidate:
                    schedule_data = {
                        "event_id": event["id"],
                        "crew_member_id": best_candidate["id"],
                        "role": role,
                        "status": "draft",
                        "created_by": admin_user_id,
                    }
                    result = supabase.table("schedules").insert(schedule_data).execute()
                    if result.data:
                        new_sched = result.data[0]
                        existing_schedules.append(new_sched)
                        assigned_count += 1
                        created += 1
                else:
                    flagged.append({
                        "event_id": event["id"],
                        "event_name": event["name"],
                        "role": role,
                        "needed": count - assigned_count,
                    })
                    break

    return {
        "status": "success",
        "created": created,
        "flagged": flagged,
        "message": f"Generated {created} schedule assignments. {len(flagged)} slots need review." if flagged else f"Generated {created} schedule assignments."
    }

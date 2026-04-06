from datetime import datetime, timedelta, date, time
from typing import List, Dict, Any, Optional
from uuid import UUID

from app.schemas.conflicts import Conflict, ConflictType, ConflictResponse
from app.core.database import supabase


def get_rules_config() -> Dict[str, Any]:
    result = supabase.table("rules_config").select("*").execute()
    return {item["key"]: item["value"] for item in result.data}


def detect_conflicts(
    schedule_id: Optional[str] = None,
    crew_member_id: Optional[str] = None,
    event_id: Optional[str] = None,
    month: Optional[int] = None,
    year: Optional[int] = None,
) -> ConflictResponse:
    conflicts: List[Conflict] = []
    rules = get_rules_config()
    rest_hours = rules.get("REST_WINDOW", {}).get("hours", 12)
    max_duties = rules.get("CONSECUTIVE_DUTY_LIMIT", {}).get("max_duties", 5)
    rolling_days = rules.get("CONSECUTIVE_DUTY_LIMIT", {}).get("rolling_days", 7)

    query = supabase.table("schedules").select("*, events!inner(*)")

    if schedule_id:
        query = query.eq("id", schedule_id)
    if crew_member_id:
        query = query.eq("crew_member_id", crew_member_id)
    if event_id:
        query = query.eq("event_id", event_id)
    if month and year:
        start_date = date(year, month, 1)
        end_date = date(year, month + 1, 1) - timedelta(days=1) if month < 12 else date(year + 1, 1, 1) - timedelta(days=1)
        query = query.gte("events.date", str(start_date)).lte("events.date", str(end_date))

    result = query.execute()
    schedules = result.data

    if not schedules:
        return ConflictResponse(conflicts=[], is_valid=True)

    crew_schedules: Dict[str, List[Dict]] = {}
    for sched in schedules:
        cid = sched["crew_member_id"]
        if cid not in crew_schedules:
            crew_schedules[cid] = []
        crew_schedules[cid].append(sched)

    for crew_id, crew_scheds in crew_schedules.items():
        crew_result = supabase.table("crew_members").select("*").eq("id", crew_id).execute()
        if not crew_result.data:
            continue
        crew = crew_result.data[0]

        sorted_scheds = sorted(
            crew_scheds,
            key=lambda s: datetime.combine(
                date.fromisoformat(s["events"]["date"]),
                time.fromisoformat(s["events"]["start_time"])
            )
        )

        for i, sched in enumerate(sorted_scheds):
            evt = sched["events"]
            sched_date = date.fromisoformat(evt["date"])
            sched_start = time.fromisoformat(evt["start_time"])
            sched_end = time.fromisoformat(evt["end_time"])

            if sched["role"] not in crew.get("roles", []):
                conflicts.append(Conflict(
                    type=ConflictType.role_mismatch,
                    schedule_id=UUID(sched["id"]) if sched.get("id") else None,
                    crew_member_id=UUID(crew_id),
                    event_id=UUID(evt["id"]),
                    message=f"{crew['name']} assigned to '{sched['role']}' but does not hold this role",
                ))

            blackout_result = supabase.table("availability").select("*").eq("crew_member_id", crew_id).eq("blackout_date", str(sched_date)).execute()
            if blackout_result.data:
                conflicts.append(Conflict(
                    type=ConflictType.availability,
                    schedule_id=UUID(sched["id"]) if sched.get("id") else None,
                    crew_member_id=UUID(crew_id),
                    event_id=UUID(evt["id"]),
                    message=f"{crew['name']} is unavailable on {sched_date}",
                ))

            for j, other_sched in enumerate(sorted_scheds):
                if i == j:
                    continue
                other_evt = other_sched["events"]
                other_date = date.fromisoformat(other_evt["date"])
                other_start = time.fromisoformat(other_evt["start_time"])
                other_end = time.fromisoformat(other_evt["end_time"])

                if sched["id"] == other_sched["id"]:
                    continue

                if sched_date == other_date:
                    if sched["event_id"] == other_sched["event_id"]:
                        continue

                    conflicts.append(Conflict(
                        type=ConflictType.double_booking,
                        schedule_id=UUID(sched["id"]) if sched.get("id") else None,
                        crew_member_id=UUID(crew_id),
                        event_id=UUID(evt["id"]),
                        message=f"{crew['name']} double-booked on {sched_date}: {evt['name']} vs {other_evt['name']}",
                    ))

                sched_datetime = datetime.combine(sched_date, sched_end)
                other_datetime = datetime.combine(other_date, other_start)

                if sched_datetime < other_datetime:
                    gap = other_datetime - sched_datetime
                    if gap < timedelta(hours=rest_hours):
                        if sched["id"] and other_sched["id"]:
                            conflict_id = min(sched["id"], other_sched["id"])
                        else:
                            conflict_id = None

                        has_conflict = any(
                            c.type == ConflictType.rest_window and c.schedule_id == (UUID(conflict_id) if conflict_id else None)
                            for c in conflicts
                        )
                        if not has_conflict:
                            conflicts.append(Conflict(
                                type=ConflictType.rest_window,
                                schedule_id=UUID(conflict_id) if conflict_id else None,
                                crew_member_id=UUID(crew_id),
                                event_id=UUID(evt["id"]),
                                message=f"{crew['name']} has only {gap.total_seconds() / 3600:.1f}h rest (min: {rest_hours}h) between duties",
                            ))

        duty_window_start = min(
            (date.fromisoformat(s["events"]["date"]) for s in sorted_scheds),
            default=None
        )
        duty_window_end = max(
            (date.fromisoformat(s["events"]["date"]) for s in sorted_scheds),
            default=None
        )

        if duty_window_start and duty_window_end:
            current = duty_window_start
            while current <= duty_window_end:
                window_start = current - timedelta(days=rolling_days)
                duties_in_window = sum(
                    1 for s in sorted_scheds
                    if window_start <= date.fromisoformat(s["events"]["date"]) <= current
                )
                if duties_in_window > max_duties:
                    conflicts.append(Conflict(
                        type=ConflictType.consecutive_limit,
                        crew_member_id=UUID(crew_id),
                        event_id=UUID(sorted_scheds[-1]["events"]["id"]),
                        message=f"{crew['name']} has {duties_in_window} duties in {rolling_days}-day window (max: {max_duties})",
                    ))
                current += timedelta(days=1)

    return ConflictResponse(
        conflicts=conflicts,
        is_valid=len(conflicts) == 0
    )

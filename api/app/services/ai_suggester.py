"""
AI Schedule Suggestion Service using Gemini Flash.
Suggests best crew assignment for ambiguous/gap slots.
"""
import os
from typing import Dict, Any, Optional, List
from app.core.config import settings
from app.core.database import supabase


def get_gemini_client():
    """Initialize Gemini client."""
    try:
        from google import genai
        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        return client
    except Exception as e:
        print(f"Failed to initialize Gemini client: {e}")
        return None


def get_crew_history(crew_member_id: str, limit: int = 10) -> List[Dict]:
    """Get recent schedule history for a crew member."""
    result = (
        supabase.table("schedules")
        .select("*, events!inner(name, date, type)")
        .eq("crew_member_id", crew_member_id)
        .order("created_at", desc=True)
        .limit(limit)
        .execute()
    )
    return result.data


def get_crew_for_role(role: str) -> List[Dict]:
    """Get active crew members who can fulfill a role."""
    result = (
        supabase.table("crew_members")
        .select("*")
        .eq("status", "active")
        .execute()
    )
    return [c for c in result.data if role in c.get("roles", [])]


async def suggest_crew_assignment(
    event_id: str,
    role: str,
    context: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """
    Ask Gemini Flash to suggest the best crew for a slot.
    Returns: {"crew_id": "...", "crew_name": "...", "reason": "..."} or None.
    """
    if not settings.GEMINI_API_KEY:
        return None

    event_result = supabase.table("events").select("*").eq("id", event_id).execute()
    if not event_result.data:
        return None
    event = event_result.data[0]

    available_crew = get_crew_for_role(role)
    if not available_crew:
        return None

    crew_details = []
    for crew in available_crew:
        history = get_crew_history(crew["id"], limit=5)
        recent_events = [h["events"]["name"] for h in history[:3]] if history else []
        crew_details.append({
            "id": crew["id"],
            "name": crew["name"],
            "role": role,
            "location_priority": crew["location_priority"],
            "recent_assignments": recent_events,
            "duty_count_this_month": len(history),
        })

    prompt = f"""You are a scheduling assistant for a production crew. 
Given an event and available crew, suggest the BEST crew member for the role.

Event: {event['name']}
Date: {event['date']}
Location: {event['location']}
Type: {event['type']}
Role needed: {role}
Context: {context or 'No additional context'}

Available crew:
{chr(10).join([f"- {c['name']} ({c['location_priority']}), recent: {c['recent_assignments']}, duties this month: {c['duty_count_this_month']}" for c in crew_details])}

Respond with ONLY JSON (no markdown formatting):
{{"crew_id": "crew-xxx", "crew_name": "Name", "reason": "1-2 sentence reason for this choice"}}

Choose the crew member who:
1. Has the required role
2. Has the best location match (main > secondary for main venue)
3. Has fewer recent duties (better availability)
4. Has relevant recent experience""""

    try:
        client = get_gemini_client()
        if not client:
            return None

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
        )

        import json
        import re

        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.startswith("```"):
            text = text[3:]
        if text.endswith("```"):
            text = text[:-3]

        suggestion = json.loads(text.strip())
        return suggestion

    except Exception as e:
        print(f"Gemini suggestion failed: {e}")
        return None

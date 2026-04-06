from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from app.core.security import require_admin
from app.services.ai_suggester import suggest_crew_assignment
from app.services.export_service import generate_excel, generate_pdf
from typing import Optional

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("/suggest")
async def get_ai_suggestion(
    event_id: str,
    role: str,
    context: Optional[str] = None,
    admin: dict = Depends(require_admin),
):
    suggestion = await suggest_crew_assignment(event_id, role, context)
    if not suggestion:
        raise HTTPException(status_code=503, detail="AI suggestion unavailable. Check GEMINI_API_KEY.")
    return suggestion

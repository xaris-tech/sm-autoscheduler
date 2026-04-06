from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import StreamingResponse
from app.core.security import require_admin
from app.services.export_service import generate_excel, generate_pdf

router = APIRouter(prefix="/export", tags=["export"])


@router.get("/excel")
async def export_excel(
    year: int = Query(None),
    month: int = Query(None, le=12, ge=1),
    event_id: str = Query(None),
    crew_member_id: str = Query(None),
    admin: dict = Depends(require_admin),
):
    if not any([year and month, event_id, crew_member_id]):
        raise HTTPException(status_code=400, detail="Must specify year+month, event_id, or crew_member_id")

    try:
        excel_data = generate_excel(year=year, month=month, event_id=event_id, crew_member_id=crew_member_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ImportError as e:
        raise HTTPException(status_code=503, detail=str(e))

    filename = f"schedule_{year}-{month:02d}.xlsx" if year and month else f"schedule_{event_id or crew_member_id}.xlsx"

    return StreamingResponse(
        iter([excel_data]),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )


@router.get("/pdf")
async def export_pdf(
    year: int = Query(None),
    month: int = Query(None, le=12, ge=1),
    event_id: str = Query(None),
    crew_member_id: str = Query(None),
    admin: dict = Depends(require_admin),
):
    if not any([year and month, event_id, crew_member_id]):
        raise HTTPException(status_code=400, detail="Must specify year+month, event_id, or crew_member_id")

    try:
        pdf_data = generate_pdf(year=year, month=month, event_id=event_id, crew_member_id=crew_member_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ImportError as e:
        raise HTTPException(status_code=503, detail=str(e))

    filename = f"schedule_{year}-{month:02d}.pdf" if year and month else f"schedule_{event_id or crew_member_id}.pdf"

    return StreamingResponse(
        iter([pdf_data]),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

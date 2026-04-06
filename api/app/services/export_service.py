"""
Export Service for Excel and PDF generation.
"""
import io
from typing import Optional, List, Dict, Any
from datetime import date
from app.core.database import supabase


def get_schedule_for_month(year: int, month: int) -> List[Dict]:
    """Get all schedules for a given month."""
    start_date = f"{year}-{month:02d}-01"
    if month == 12:
        end_date = f"{year + 1}-01-01"
    else:
        end_date = f"{year}-{month + 1:02d}-01"

    result = (
        supabase.table("schedules")
        .select("*, crew_members!inner(name, roles), events!inner(name, date, location, type, start_time, end_time)")
        .gte("events.date", start_date)
        .lt("events.date", end_date)
        .order("events.date")
        .execute()
    )
    return result.data


def get_schedule_for_event(event_id: str) -> List[Dict]:
    """Get all schedules for a specific event."""
    result = (
        supabase.table("schedules")
        .select("*, crew_members!inner(name, roles)")
        .eq("event_id", event_id)
        .execute()
    )
    return result.data


def get_schedule_for_crew(crew_member_id: str) -> List[Dict]:
    """Get all schedules for a specific crew member."""
    result = (
        supabase.table("schedules")
        .select("*, events!inner(name, date, location, type, start_time, end_time)")
        .eq("crew_member_id", crew_member_id)
        .eq("status", "published")
        .order("events.date")
        .execute()
    )
    return result.data


def generate_excel(
    year: Optional[int] = None,
    month: Optional[int] = None,
    event_id: Optional[str] = None,
    crew_member_id: Optional[str] = None,
) -> bytes:
    """Generate Excel file with schedule data."""
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
        from openpyxl.utils import get_column_letter
    except ImportError:
        raise ImportError("openpyxl is required. Install with: pip install openpyxl")

    wb = Workbook()
    ws = wb.active
    ws.title = "Schedule"

    header_fill = PatternFill(start_color="7B5EA7", end_color="7B5EA7", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=11)
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    if event_id:
        schedules = get_schedule_for_event(event_id)
        headers = ["Crew Member", "Role", "Status", "Notes"]
    elif crew_member_id:
        schedules = get_schedule_for_crew(crew_member_id)
        headers = ["Event", "Date", "Location", "Role", "Status", "Notes"]
    elif year and month:
        schedules = get_schedule_for_month(year, month)
        headers = ["Date", "Event", "Location", "Type", "Crew Member", "Role", "Status"]
    else:
        raise ValueError("Must specify either (year, month), event_id, or crew_member_id")

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header.upper())
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center')
        cell.border = thin_border

    for row_idx, sched in enumerate(schedules, 2):
        crew = sched.get("crew_members", {})
        event = sched.get("events", {})

        if event_id:
            ws.cell(row=row_idx, column=1, value=crew.get("name", "")).border = thin_border
            ws.cell(row=row_idx, column=2, value=sched.get("role", "")).border = thin_border
            ws.cell(row=row_idx, column=3, value=sched.get("status", "")).border = thin_border
            ws.cell(row=row_idx, column=4, value=sched.get("notes", "")).border = thin_border

        elif crew_member_id:
            ws.cell(row=row_idx, column=1, value=event.get("name", "")).border = thin_border
            ws.cell(row=row_idx, column=2, value=str(event.get("date", ""))).border = thin_border
            ws.cell(row=row_idx, column=3, value=event.get("location", "")).border = thin_border
            ws.cell(row=row_idx, column=4, value=sched.get("role", "")).border = thin_border
            ws.cell(row=row_idx, column=5, value=sched.get("status", "")).border = thin_border
            ws.cell(row=row_idx, column=6, value=sched.get("notes", "")).border = thin_border

        else:
            ws.cell(row=row_idx, column=1, value=str(event.get("date", ""))).border = thin_border
            ws.cell(row=row_idx, column=2, value=event.get("name", "")).border = thin_border
            ws.cell(row=row_idx, column=3, value=event.get("location", "")).border = thin_border
            ws.cell(row=row_idx, column=4, value=event.get("type", "")).border = thin_border
            ws.cell(row=row_idx, column=5, value=crew.get("name", "")).border = thin_border
            ws.cell(row=row_idx, column=6, value=sched.get("role", "")).border = thin_border
            ws.cell(row=row_idx, column=7, value=sched.get("status", "")).border = thin_border

    for col in range(1, len(headers) + 1):
        ws.column_dimensions[get_column_letter(col)].width = 20

    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()


def generate_pdf(
    year: Optional[int] = None,
    month: Optional[int] = None,
    event_id: Optional[str] = None,
    crew_member_id: Optional[str] = None,
) -> bytes:
    """Generate PDF file with schedule data."""
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    except ImportError:
        raise ImportError("reportlab is required. Install with: pip install reportlab")

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(letter), rightMargin=0.5*inch, leftMargin=0.5*inch, topMargin=0.5*inch, bottomMargin=0.5*inch)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontSize=16, spaceAfter=12)
    heading_style = ParagraphStyle('Heading', parent=styles['Heading2'], fontSize=12, spaceAfter=8)

    elements = []

    if event_id:
        evt_result = supabase.table("events").select("*").eq("id", event_id).execute()
        event = evt_result.data[0] if evt_result.data else {}
        elements.append(Paragraph(f"Schedule: {event.get('name', 'Event')}", title_style))
        schedules = get_schedule_for_event(event_id)
        data = [["Crew Member", "Role", "Status"]] + [[s.get("crew_members", {}).get("name", ""), s.get("role", ""), s.get("status", "")] for s in schedules]

    elif crew_member_id:
        crew_result = supabase.table("crew_members").select("*").eq("id", crew_member_id).execute()
        crew = crew_result.data[0] if crew_result.data else {}
        elements.append(Paragraph(f"Schedule: {crew.get('name', 'Crew')}", title_style))
        schedules = get_schedule_for_crew(crew_member_id)
        data = [["Event", "Date", "Location", "Role", "Status"]] + [
            [s.get("events", {}).get("name", ""), str(s.get("events", {}).get("date", "")), 
             s.get("events", {}).get("location", ""), s.get("role", ""), s.get("status", "")]
            for s in schedules
        ]

    elif year and month:
        from calendar import month_name
        elements.append(Paragraph(f"Schedule: {month_name[month]} {year}", title_style))
        schedules = get_schedule_for_month(year, month)
        data = [["Date", "Event", "Location", "Type", "Crew", "Role"]] + [
            [str(s.get("events", {}).get("date", "")), s.get("events", {}).get("name", ""),
             s.get("events", {}).get("location", ""), s.get("events", {}).get("type", ""),
             s.get("crew_members", {}).get("name", ""), s.get("role", "")]
            for s in schedules
        ]
    else:
        raise ValueError("Must specify either (year, month), event_id, or crew_member_id")

    if data:
        table = Table(data, colWidths=[2*inch, 2*inch, 2*inch, 1*inch, 1.5*inch, 1*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#7B5EA7")),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F5F5")]),
        ]))
        elements.append(table)
    else:
        elements.append(Paragraph("No schedules found.", styles['Normal']))

    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()

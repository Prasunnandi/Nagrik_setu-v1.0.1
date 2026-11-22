from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional, Dict
import time
import uuid

from app.models import Grievance, GrievanceCreate, GrievanceStatus, GrievanceCategory

app = FastAPI(
    title="Nagrik Setu Civic Governance API",
    description="Citizen Grievance Redressal and Municipal Service Delivery Platform",
    version="1.0.1"
)

# In-memory storage for civic grievances
GRIEVANCES_DB: Dict[str, Grievance] = {}

# SLA durations in hours based on category
SLA_HOURS = {
    GrievanceCategory.DRAINAGE_SEWAGE: 24.0,
    GrievanceCategory.WATER_SUPPLY: 24.0,
    GrievanceCategory.ROADS_POTHOLES: 72.0,
    GrievanceCategory.STREETLIGHTS: 48.0,
    GrievanceCategory.SANITATION_GARBAGE: 12.0,
    GrievanceCategory.PUBLIC_HEALTH: 24.0
}

@app.post("/api/v1/grievances", response_model=Grievance, status_code=201)
def file_grievance(payload: GrievanceCreate):
    ticket_id = f"NS-{payload.ward_number}-{str(uuid.uuid4())[:6].upper()}"
    now = time.time()
    sla_hours = SLA_HOURS.get(payload.category, 48.0)
    deadline = now + (sla_hours * 3600.0)

    grievance = Grievance(
        id=ticket_id,
        citizen_name=payload.citizen_name,
        phone_number=payload.phone_number,
        category=payload.category,
        ward_number=payload.ward_number,
        location_address=payload.location_address,
        latitude=payload.latitude,
        longitude=payload.longitude,
        description=payload.description,
        urgency_level=payload.urgency_level,
        status=GrievanceStatus.SUBMITTED,
        assigned_officer=f"Ward Officer (Ward {payload.ward_number})",
        created_at_timestamp=now,
        sla_deadline_timestamp=deadline
    )

    GRIEVANCES_DB[ticket_id] = grievance
    return grievance

@app.get("/api/v1/grievances", response_model=List[Grievance])
def list_grievances(
    ward: Optional[int] = Query(None, description="Filter by Ward number"),
    category: Optional[GrievanceCategory] = Query(None, description="Filter by category"),
    status: Optional[GrievanceStatus] = Query(None, description="Filter by status")
):
    results = list(GRIEVANCES_DB.values())
    if ward:
        results = [g for g in results if g.ward_number == ward]
    if category:
        results = [g for g in results if g.category == category]
    if status:
        results = [g for g in results if g.status == status]
    return results

@app.get("/api/v1/grievances/{ticket_id}", response_model=Grievance)
def get_grievance_status(ticket_id: str):
    if ticket_id not in GRIEVANCES_DB:
        raise HTTPException(status_code=404, detail="Grievance ticket not found")
    return GRIEVANCES_DB[ticket_id]

@app.patch("/api/v1/grievances/{ticket_id}/resolve", response_model=Grievance)
def resolve_grievance(ticket_id: str, notes: str):
    if ticket_id not in GRIEVANCES_DB:
        raise HTTPException(status_code=404, detail="Ticket not found")
    g = GRIEVANCES_DB[ticket_id]
    g.status = GrievanceStatus.RESOLVED
    g.resolution_notes = notes
    return g

@app.get("/api/v1/analytics/ward-summary")
def get_ward_summary():
    total = len(GRIEVANCES_DB)
    resolved = sum(1 for g in GRIEVANCES_DB.values() if g.status == GrievanceStatus.RESOLVED)
    pending = total - resolved
    now = time.time()
    breached = sum(1 for g in GRIEVANCES_DB.values() if g.status != GrievanceStatus.RESOLVED and now > g.sla_deadline_timestamp)

    return {
        "total_grievances": total,
        "resolved_grievances": resolved,
        "pending_grievances": pending,
        "resolution_rate_pct": round((resolved / total * 100.0) if total > 0 else 100.0, 1),
        "sla_breaches": breached
    }

from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional, List
import time

class GrievanceCategory(str, Enum):
    ROADS_POTHOLES = "ROADS_POTHOLES"
    SANITATION_GARBAGE = "SANITATION_GARBAGE"
    WATER_SUPPLY = "WATER_SUPPLY"
    STREETLIGHTS = "STREETLIGHTS"
    DRAINAGE_SEWAGE = "DRAINAGE_SEWAGE"
    PUBLIC_HEALTH = "PUBLIC_HEALTH"

class GrievanceStatus(str, Enum):
    SUBMITTED = "SUBMITTED"
    ASSIGNED_TO_WARD = "ASSIGNED_TO_WARD"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    REJECTED = "REJECTED"

class GrievanceCreate(BaseModel):
    citizen_name: str
    phone_number: str
    category: GrievanceCategory
    ward_number: int = Field(ge=1, le=250)
    location_address: str
    latitude: float
    longitude: float
    description: str
    urgency_level: str = "NORMAL"  # "LOW", "NORMAL", "HIGH", "EMERGENCY"

class Grievance(BaseModel):
    id: str
    citizen_name: str
    phone_number: str
    category: GrievanceCategory
    ward_number: int
    location_address: str
    latitude: float
    longitude: float
    description: str
    urgency_level: str
    status: GrievanceStatus = GrievanceStatus.SUBMITTED
    assigned_officer: Optional[str] = None
    resolution_notes: Optional[str] = None
    created_at_timestamp: float = Field(default_factory=time.time)
    sla_deadline_timestamp: float

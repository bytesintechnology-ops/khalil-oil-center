from __future__ import annotations
from typing import Optional, Any
from pydantic import BaseModel, Field


class VinDecodeRequest(BaseModel):
    vin: str = Field(..., min_length=17, max_length=17)


class DecodedVehicle(BaseModel):
    vin: str
    year: Optional[str] = None
    make: Optional[str] = None
    model: Optional[str] = None
    trim: Optional[str] = None
    engine_displacement_l: Optional[str] = None
    engine_cylinders: Optional[str] = None
    engine_model: Optional[str] = None
    fuel_type: Optional[str] = None
    transmission_style: Optional[str] = None
    drive_type: Optional[str] = None
    body_class: Optional[str] = None
    error_code: Optional[str] = None
    error_text: Optional[str] = None


class ComponentOut(BaseModel):
    id: str
    code: str
    name_en: str
    name_ar: str

    model_config = {"from_attributes": True}


class VehicleProfile(BaseModel):
    configuration_id: Optional[str]
    decoded: DecodedVehicle
    components: list[ComponentOut]
    confidence: str  # "high" | "medium" | "low"
    notes: list[str]


class RequirementOut(BaseModel):
    id: str
    viscosity: Optional[str]
    api_spec: Optional[str]
    acea_spec: Optional[str]
    ilsac_spec: Optional[str]
    jaso_spec: Optional[str]
    oem_approval: Optional[str]
    capacity_with_filter_l: Optional[float]
    capacity_without_filter_l: Optional[float]
    service_interval_km: Optional[int]
    notes: Optional[str]
    verified: bool

    model_config = {"from_attributes": True}


class ProductApprovalOut(BaseModel):
    approval_code: str
    evidence_url: Optional[str]

    model_config = {"from_attributes": True}


class ProductOut(BaseModel):
    id: str
    brand_name: str
    name: str
    category: str
    viscosity: Optional[str]
    api_spec: Optional[str]
    acea_spec: Optional[str]
    ilsac_spec: Optional[str]
    jaso_spec: Optional[str]
    tds_url: Optional[str]
    status: str  # OFFICIALLY_APPROVED | SPECIFICATION_MATCH
    reasons: list[str]
    approvals: list[ProductApprovalOut]


class RecommendationResponse(BaseModel):
    requirement: Optional[RequirementOut]
    products: list[ProductOut]
    warning: Optional[str] = None


class AdminCorrectionRequest(BaseModel):
    entity: str
    entity_id: str
    fields: dict[str, Any]


class AdminCorrectionResponse(BaseModel):
    status: str
    entity_id: str


class TokenRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class HealthResponse(BaseModel):
    status: str

from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import create_access_token, get_admin_user, verify_password
from app.database import get_db
from app.models import AuditLog, LubricantRequirement, User
from app.schemas import (
    AdminCorrectionRequest,
    AdminCorrectionResponse,
    TokenResponse,
)

router = APIRouter(tags=["auth/admin"])

ALLOWED_ENTITIES = {
    "lubricant_requirements": LubricantRequirement,
}
ALLOWED_FIELDS = {
    "lubricant_requirements": {
        "viscosity", "api_spec", "acea_spec", "ilsac_spec", "jaso_spec",
        "oem_approval", "capacity_with_filter_l", "capacity_without_filter_l",
        "service_interval_km", "notes", "verified",
    },
}


@router.post("/api/auth/token", response_model=TokenResponse)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(User).where(User.email == form_data.username))
    user = result.scalar_one_or_none()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token({"sub": user.id, "is_admin": user.is_admin})
    return TokenResponse(access_token=token)


@router.post("/api/admin/corrections", response_model=AdminCorrectionResponse)
async def apply_correction(
    body: AdminCorrectionRequest,
    current_user: User = Depends(get_admin_user),
    db: AsyncSession = Depends(get_db),
):
    model_cls = ALLOWED_ENTITIES.get(body.entity)
    if not model_cls:
        raise HTTPException(status_code=400, detail=f"Entity '{body.entity}' is not correctable.")

    result = await db.execute(select(model_cls).where(model_cls.id == body.entity_id))
    obj = result.scalar_one_or_none()
    if not obj:
        raise HTTPException(status_code=404, detail="Entity not found.")

    allowed = ALLOWED_FIELDS.get(body.entity, set())
    for field, value in body.fields.items():
        if field not in allowed:
            raise HTTPException(status_code=400, detail=f"Field '{field}' is not editable.")
        setattr(obj, field, value)

    log = AuditLog(
        user_id=current_user.id,
        action="correction",
        entity=body.entity,
        entity_id=body.entity_id,
        payload=body.fields,
        created_at=datetime.now(timezone.utc),
    )
    db.add(log)
    await db.flush()

    return AdminCorrectionResponse(status="applied", entity_id=body.entity_id)

from datetime import datetime, timezone

import httpx
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import SearchHistory, VehicleVinRecord
from app.schemas import VehicleProfile, VinDecodeRequest
from app.services.vehicle_matcher import find_configuration, get_components_for_config
from app.services.vin_providers import decode_nhtsa, parse_nhtsa_result, validate_vin

router = APIRouter(prefix="/api/vin", tags=["vin"])


@router.post("/decode", response_model=VehicleProfile)
async def decode_vin(
    request: Request,
    body: VinDecodeRequest,
    db: AsyncSession = Depends(get_db),
):
    vin = body.vin.upper().strip()
    error = validate_vin(vin)
    if error:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=error)

    # Check cache
    cached = await db.execute(select(VehicleVinRecord).where(VehicleVinRecord.vin == vin))
    cached_record = cached.scalar_one_or_none()

    if cached_record and cached_record.raw_decode:
        raw = cached_record.raw_decode
        decoded, notes = parse_nhtsa_result(raw, vin)
        config_id = cached_record.configuration_id
        confidence = cached_record.confidence or "medium"
    else:
        async with httpx.AsyncClient() as client:
            raw = await decode_nhtsa(vin, client)

        decoded, notes = parse_nhtsa_result(raw, vin)
        config_id, confidence, match_notes = await find_configuration(db, decoded)
        notes.extend(match_notes)

        # Save or update record
        if cached_record:
            cached_record.raw_decode = raw
            cached_record.configuration_id = config_id
            cached_record.confidence = confidence
        else:
            record = VehicleVinRecord(
                vin=vin,
                configuration_id=config_id,
                raw_decode=raw,
                decode_source="nhtsa",
                confidence=confidence,
            )
            db.add(record)

    # Save search history
    history = SearchHistory(
        vin=vin,
        configuration_id=config_id,
        created_at=datetime.now(timezone.utc),
    )
    db.add(history)
    await db.flush()

    components = []
    if config_id:
        components = await get_components_for_config(db, config_id)
    else:
        notes.append("No configuration found for this vehicle in the database.")

    return VehicleProfile(
        configuration_id=config_id,
        decoded=decoded,
        components=components,
        confidence=confidence,
        notes=notes,
    )

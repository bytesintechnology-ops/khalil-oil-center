from datetime import datetime, timezone
from typing import Optional

import httpx
from fastapi import APIRouter, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import AsyncSessionLocal
from app.models import SearchHistory, VehicleVinRecord
from app.schemas import VehicleProfile, VinDecodeRequest
from app.services.vehicle_matcher import find_configuration, get_components_for_config
from app.services.vin_providers import decode_nhtsa, parse_nhtsa_result, validate_vin

router = APIRouter(prefix="/api/vin", tags=["vin"])


async def _try_get_db() -> Optional[AsyncSession]:
    """Return a live DB session or None if the database is unreachable."""
    try:
        session = AsyncSessionLocal()
        # Probe the connection so we know it works before we use it.
        await session.connection()
        return session
    except Exception:
        try:
            await session.close()
        except Exception:
            pass
        return None


@router.post("/decode", response_model=VehicleProfile)
async def decode_vin(
    request: Request,
    body: VinDecodeRequest,
):
    vin = body.vin.upper().strip()
    error = validate_vin(vin)
    if error:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=error)

    db = await _try_get_db()
    cached_record = None

    # --- DB cache lookup (optional) ---
    if db is not None:
        try:
            result = await db.execute(select(VehicleVinRecord).where(VehicleVinRecord.vin == vin))
            cached_record = result.scalar_one_or_none()
        except Exception:
            cached_record = None

    if cached_record and cached_record.raw_decode:
        raw = cached_record.raw_decode
        decoded, notes = parse_nhtsa_result(raw, vin)
        config_id = cached_record.configuration_id
        confidence = cached_record.confidence or "medium"
    else:
        # --- NHTSA decode (always works without DB) ---
        try:
            async with httpx.AsyncClient() as client:
                raw = await decode_nhtsa(vin, client)
        except Exception as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Could not reach NHTSA API: {exc}",
            )

        decoded, notes = parse_nhtsa_result(raw, vin)
        config_id, confidence = None, "low"

        # --- DB: match configuration (optional) ---
        if db is not None:
            try:
                config_id, confidence, match_notes = await find_configuration(db, decoded)
                notes.extend(match_notes)
            except Exception:
                notes.append("Configuration matching unavailable (DB offline).")

        # --- DB: save record (optional) ---
        if db is not None:
            try:
                if cached_record:
                    cached_record.raw_decode = raw
                    cached_record.configuration_id = config_id
                    cached_record.confidence = confidence
                else:
                    db.add(VehicleVinRecord(
                        vin=vin,
                        configuration_id=config_id,
                        raw_decode=raw,
                        decode_source="nhtsa",
                        confidence=confidence,
                    ))
            except Exception:
                pass

    # --- DB: save search history (optional) ---
    if db is not None:
        try:
            db.add(SearchHistory(
                vin=vin,
                configuration_id=config_id,
                created_at=datetime.now(timezone.utc),
            ))
            await db.commit()
        except Exception:
            try:
                await db.rollback()
            except Exception:
                pass

    if db is not None:
        try:
            await db.close()
        except Exception:
            pass

    # --- Fetch lubricant components (optional) ---
    components = []
    if config_id and db is not None:
        fresh_db = await _try_get_db()
        if fresh_db is not None:
            try:
                components = await get_components_for_config(fresh_db, config_id)
            except Exception:
                pass
            finally:
                try:
                    await fresh_db.close()
                except Exception:
                    pass
    elif not config_id:
        notes.append("No configuration found for this vehicle in the database.")

    return VehicleProfile(
        configuration_id=config_id,
        decoded=decoded,
        components=components,
        confidence=confidence,
        notes=notes,
    )

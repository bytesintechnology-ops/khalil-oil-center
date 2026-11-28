"""VIN decode providers: NHTSA (primary, free) and optional Auto.dev."""
from __future__ import annotations
import re
from typing import Optional

import httpx

from app.config import get_settings
from app.schemas import DecodedVehicle

settings = get_settings()

VIN_RE = re.compile(r"^[A-HJ-NPR-Z0-9]{17}$", re.IGNORECASE)

NHTSA_URL = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValuesExtended/{vin}?format=json"
AUTODEV_URL = "https://api.auto.dev/vin/{vin}"


def validate_vin(vin: str) -> Optional[str]:
    """Return error string if invalid, None if valid."""
    if len(vin) != 17:
        return "VIN must be exactly 17 characters"
    if re.search(r"[IOQ]", vin, re.IGNORECASE):
        return "VIN must not contain I, O, or Q"
    if not VIN_RE.match(vin):
        return "VIN contains invalid characters"
    return None


async def decode_nhtsa(vin: str, client: httpx.AsyncClient) -> dict:
    url = NHTSA_URL.format(vin=vin.upper())
    response = await client.get(url, timeout=15.0)
    response.raise_for_status()
    data = response.json()
    results = data.get("Results", [])
    if not results:
        return {}
    return results[0]


async def decode_autodev(vin: str, client: httpx.AsyncClient) -> Optional[dict]:
    if not settings.autodev_api_key:
        return None
    try:
        url = AUTODEV_URL.format(vin=vin.upper())
        response = await client.get(
            url,
            headers={"Authorization": f"Bearer {settings.autodev_api_key}"},
            timeout=10.0,
        )
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    return None


def parse_nhtsa_result(raw: dict, vin: str) -> tuple[DecodedVehicle, list[str]]:
    """Return (DecodedVehicle, notes). Notes include NHTSA warnings."""
    notes: list[str] = []
    error_code = raw.get("ErrorCode", "0")
    error_text = raw.get("ErrorText", "")

    # Only surface notes for codes that indicate a real decode failure.
    # Codes 1 (check digit) and 8 (no detailed data) still produce usable results.
    INFORMATIONAL_CODES = {"0", "1", "8", "1,8", "8,1"}
    if error_code and error_code not in INFORMATIONAL_CODES:
        notes.append(f"NHTSA warning [{error_code}]: {error_text}")

    vehicle = DecodedVehicle(
        vin=vin.upper(),
        year=raw.get("ModelYear") or None,
        make=raw.get("Make") or None,
        model=raw.get("Model") or None,
        trim=raw.get("Trim") or None,
        engine_displacement_l=raw.get("DisplacementL") or None,
        engine_cylinders=raw.get("EngineCylinders") or None,
        engine_model=raw.get("EngineModel") or None,
        fuel_type=raw.get("FuelTypePrimary") or None,
        transmission_style=raw.get("TransmissionStyle") or None,
        drive_type=raw.get("DriveType") or None,
        body_class=raw.get("BodyClass") or None,
        error_code=error_code or None,
        error_text=error_text or None,
    )
    return vehicle, notes

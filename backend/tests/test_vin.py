"""VIN validation and decoding tests. No external API calls."""
import pytest
from unittest.mock import AsyncMock, patch

from app.services.vin_providers import validate_vin, parse_nhtsa_result, decode_nhtsa
from app.schemas import DecodedVehicle


def test_reject_vin_too_short():
    assert validate_vin("1HGCM82633A00000") is not None  # 16 chars


def test_reject_vin_too_long():
    assert validate_vin("1HGCM82633A0004040") is not None  # 18 chars


def test_reject_vin_contains_i():
    assert validate_vin("1HGCM82633AI04040") is not None


def test_reject_vin_contains_o():
    assert validate_vin("1HGCM82633AO04040") is not None


def test_reject_vin_contains_q():
    assert validate_vin("1HGCM82633AQ04040") is not None


def test_accept_valid_vin():
    assert validate_vin("1HGCM82633A004352") is None


def test_accept_valid_vin_uppercase():
    assert validate_vin("WDDWF4KB0FR000000") is None


def test_parse_nhtsa_success():
    raw = {
        "Make": "Toyota",
        "Model": "Corolla",
        "ModelYear": "2022",
        "DisplacementL": "1.8",
        "EngineCylinders": "4",
        "EngineModel": "2ZR-FAE",
        "FuelTypePrimary": "Gasoline",
        "TransmissionStyle": "CVT",
        "DriveType": "FWD",
        "BodyClass": "Sedan",
        "ErrorCode": "0",
        "ErrorText": "",
    }
    vehicle, notes = parse_nhtsa_result(raw, "JTDEPRAE0LJ000001")
    assert vehicle.make == "Toyota"
    assert vehicle.model == "Corolla"
    assert vehicle.year == "2022"
    assert len(notes) == 0


def test_parse_nhtsa_error_code_nonzero():
    raw = {
        "Make": "Toyota",
        "Model": "Corolla",
        "ModelYear": "2022",
        "ErrorCode": "6",
        "ErrorText": "Manufacturer is not registered with NHTSA",
    }
    vehicle, notes = parse_nhtsa_result(raw, "JTDEPRAE0LJ000001")
    assert len(notes) == 1
    assert "NHTSA warning" in notes[0]
    assert "6" in notes[0]


@pytest.mark.asyncio
async def test_decode_nhtsa_mock():
    mock_response = AsyncMock()
    mock_response.json.return_value = {
        "Results": [{"Make": "Honda", "Model": "Civic", "ModelYear": "2020", "ErrorCode": "0", "ErrorText": ""}]
    }
    mock_response.raise_for_status = lambda: None

    mock_client = AsyncMock()
    mock_client.get = AsyncMock(return_value=mock_response)

    result = await decode_nhtsa("2HGFC2F69LH000001", mock_client)
    assert result["Make"] == "Honda"
    assert result["Model"] == "Civic"

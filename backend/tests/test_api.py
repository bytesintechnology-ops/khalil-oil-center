"""API endpoint tests using in-memory SQLite. No external calls."""
import pytest
import pytest_asyncio
from datetime import datetime, timezone
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.database import Base, get_db
from app.main import app
from app import models  # noqa: F401

TEST_DB_URL = "sqlite+aiosqlite:///:memory:"


@pytest_asyncio.fixture(scope="function")
async def test_db():
    try:
        import aiosqlite  # noqa: F401
    except ImportError:
        pytest.skip("aiosqlite not installed")
    engine = create_async_engine(TEST_DB_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    SessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
    async with SessionLocal() as session:
        yield session
    await engine.dispose()


@pytest_asyncio.fixture(scope="function")
async def api_client(test_db):
    async def override_db():
        yield test_db

    app.dependency_overrides[get_db] = override_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_health(api_client):
    r = await api_client.get("/api/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_decode_vin_invalid_body(api_client):
    r = await api_client.post("/api/vin/decode", json={})
    assert r.status_code == 422


@pytest.mark.asyncio
async def test_decode_vin_short_vin(api_client):
    r = await api_client.post("/api/vin/decode", json={"vin": "SHORT"})
    assert r.status_code == 422


@pytest.mark.asyncio
async def test_recommendations_unknown_config(api_client):
    r = await api_client.get("/api/recommendations/00000000-0000-0000-0000-000000000000/ENGINE_OIL")
    assert r.status_code == 404


@pytest.mark.asyncio
async def test_recommendations_valid_fixture(test_db, api_client):
    from app.models import (
        DataSource, Manufacturer, VehicleModel, VehicleGeneration,
        VehicleEngine, VehicleTransmission, VehicleConfiguration,
        VehicleComponent, LubricantRequirement, LubricantBrand,
        LubricantProduct, LubricantProductApproval,
    )

    ds = DataSource(name="Test", url="https://example.com", license="test")
    test_db.add(ds)
    await test_db.flush()

    brand = LubricantBrand(name="TestBrand", country="US")
    test_db.add(brand)

    mfr = Manufacturer(name="Mercedes-Benz", country="DE")
    test_db.add(mfr)
    await test_db.flush()

    vmodel = VehicleModel(name="C-Class", manufacturer_id=mfr.id)
    test_db.add(vmodel)
    await test_db.flush()

    gen = VehicleGeneration(name="W205", model_id=vmodel.id, year_start=2014, year_end=2021)
    test_db.add(gen)

    eng = VehicleEngine(code="M274.920", displacement_l=2.0, cylinders=4, fuel_type="Gasoline", aspiration="Turbocharged")
    test_db.add(eng)

    trans = VehicleTransmission(code="7G-Tronic", type="Automatic", gears=7)
    test_db.add(trans)
    await test_db.flush()

    config = VehicleConfiguration(
        generation_id=gen.id, engine_id=eng.id,
        transmission_id=trans.id, drivetrain="RWD", market="Global"
    )
    test_db.add(config)

    comp = VehicleComponent(code="ENGINE_OIL", name_en="Engine Oil", name_ar="زيت المحرك")
    test_db.add(comp)
    await test_db.flush()

    req = LubricantRequirement(
        configuration_id=config.id,
        component_id=comp.id,
        viscosity="5W-30",
        api_spec="SP",
        acea_spec="A3/B4",
        oem_approval="MB 229.5",
        capacity_with_filter_l=7.0,
        service_interval_km=10000,
        verified=True,
        source_id=ds.id,
    )
    test_db.add(req)

    product = LubricantProduct(
        brand_id=brand.id,
        name="TestOil 5W-30",
        category="engine",
        viscosity="5W-30",
        api_spec="SP",
        acea_spec="A3/B4",
        source_id=ds.id,
        last_verified_at=datetime.now(timezone.utc),
    )
    test_db.add(product)
    await test_db.flush()

    approval = LubricantProductApproval(
        product_id=product.id,
        approval_code="MB 229.5",
        evidence_url="https://example.com/approval",
        verified_at=datetime.now(timezone.utc),
    )
    test_db.add(approval)
    await test_db.commit()

    r = await api_client.get(f"/api/recommendations/{config.id}/ENGINE_OIL")
    assert r.status_code == 200
    data = r.json()
    assert data["requirement"] is not None
    assert data["requirement"]["viscosity"] == "5W-30"
    assert len(data["products"]) >= 1
    assert data["products"][0]["status"] == "OFFICIALLY_APPROVED"
    assert data["warning"] is None

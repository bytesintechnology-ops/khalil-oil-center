"""Shared fixtures for all tests. No external API calls."""
import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

from app.database import Base, get_db
from app.main import app
from app import models  # noqa: F401


TEST_DB_URL = "sqlite+aiosqlite:///:memory:"


@pytest_asyncio.fixture(scope="function")
async def db_engine():
    engine = create_async_engine(TEST_DB_URL, echo=False)
    # aiosqlite support
    try:
        import aiosqlite  # noqa: F401
    except ImportError:
        pytest.skip("aiosqlite not installed")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture(scope="function")
async def db_session(db_engine):
    SessionLocal = async_sessionmaker(bind=db_engine, class_=AsyncSession, expire_on_commit=False)
    async with SessionLocal() as session:
        yield session


@pytest_asyncio.fixture(scope="function")
async def client(db_session):
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


# Seed helpers
def make_data_source(db_session):
    from app.models import DataSource
    from datetime import datetime, timezone
    ds = DataSource(name="Test Source", url="https://example.com", license="test", last_checked_at=datetime.now(timezone.utc))
    db_session.add(ds)
    return ds


def make_config(db_session, ds_id):
    from app.models import (
        Manufacturer, VehicleModel, VehicleGeneration, VehicleEngine,
        VehicleTransmission, VehicleConfiguration,
    )
    mfr = Manufacturer(name="TestMaker", country="US")
    db_session.add(mfr)
    model = VehicleModel(name="TestModel", manufacturer=mfr)
    db_session.add(model)
    gen = VehicleGeneration(name="Gen1", model=model, year_start=2019, year_end=2024)
    db_session.add(gen)
    eng = VehicleEngine(code="T16", displacement_l=1.6, cylinders=4, fuel_type="Gasoline")
    db_session.add(eng)
    trans = VehicleTransmission(code="AT6", type="Automatic", gears=6)
    db_session.add(trans)
    config = VehicleConfiguration(generation=gen, engine=eng, transmission=trans, drivetrain="FWD")
    db_session.add(config)
    return config

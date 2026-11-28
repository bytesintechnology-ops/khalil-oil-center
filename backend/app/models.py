from __future__ import annotations
import uuid
from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import (
    Boolean, DateTime, Float, ForeignKey, Integer, String, Text,
    UniqueConstraint, Index, func
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


def _uuid():
    return str(uuid.uuid4())


class DataSource(Base):
    __tablename__ = "data_sources"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    url: Mapped[Optional[str]] = mapped_column(String(1024))
    license: Mapped[Optional[str]] = mapped_column(String(255))
    last_checked_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))


class Manufacturer(Base):
    __tablename__ = "manufacturers"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    country: Mapped[Optional[str]] = mapped_column(String(100))

    models: Mapped[list[VehicleModel]] = relationship("VehicleModel", back_populates="manufacturer")


class VehicleModel(Base):
    __tablename__ = "vehicle_models"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    manufacturer_id: Mapped[str] = mapped_column(ForeignKey("manufacturers.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    manufacturer: Mapped[Manufacturer] = relationship("Manufacturer", back_populates="models")
    generations: Mapped[list[VehicleGeneration]] = relationship("VehicleGeneration", back_populates="model")

    __table_args__ = (Index("ix_vehicle_models_make_model", "manufacturer_id", "name"),)


class VehicleGeneration(Base):
    __tablename__ = "vehicle_generations"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    model_id: Mapped[str] = mapped_column(ForeignKey("vehicle_models.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    year_start: Mapped[Optional[int]] = mapped_column(Integer)
    year_end: Mapped[Optional[int]] = mapped_column(Integer)
    chassis_code: Mapped[Optional[str]] = mapped_column(String(100))

    model: Mapped[VehicleModel] = relationship("VehicleModel", back_populates="generations")
    configurations: Mapped[list[VehicleConfiguration]] = relationship("VehicleConfiguration", back_populates="generation")

    __table_args__ = (Index("ix_vehicle_generations_years", "year_start", "year_end"),)


class VehicleEngine(Base):
    __tablename__ = "vehicle_engines"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    code: Mapped[str] = mapped_column(String(100), nullable=False)
    displacement_l: Mapped[Optional[float]] = mapped_column(Float)
    cylinders: Mapped[Optional[int]] = mapped_column(Integer)
    fuel_type: Mapped[Optional[str]] = mapped_column(String(50))
    aspiration: Mapped[Optional[str]] = mapped_column(String(50))

    configurations: Mapped[list[VehicleConfiguration]] = relationship("VehicleConfiguration", back_populates="engine")


class VehicleTransmission(Base):
    __tablename__ = "vehicle_transmissions"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    code: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[Optional[str]] = mapped_column(String(50))
    gears: Mapped[Optional[int]] = mapped_column(Integer)
    manufacturer: Mapped[Optional[str]] = mapped_column(String(100))

    configurations: Mapped[list[VehicleConfiguration]] = relationship("VehicleConfiguration", back_populates="transmission")


class VehicleConfiguration(Base):
    __tablename__ = "vehicle_configurations"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    generation_id: Mapped[str] = mapped_column(ForeignKey("vehicle_generations.id"), nullable=False)
    engine_id: Mapped[str] = mapped_column(ForeignKey("vehicle_engines.id"), nullable=False)
    transmission_id: Mapped[str] = mapped_column(ForeignKey("vehicle_transmissions.id"), nullable=False)
    drivetrain: Mapped[Optional[str]] = mapped_column(String(20))
    market: Mapped[Optional[str]] = mapped_column(String(50))

    generation: Mapped[VehicleGeneration] = relationship("VehicleGeneration", back_populates="configurations")
    engine: Mapped[VehicleEngine] = relationship("VehicleEngine", back_populates="configurations")
    transmission: Mapped[VehicleTransmission] = relationship("VehicleTransmission", back_populates="configurations")
    lubricant_requirements: Mapped[list[LubricantRequirement]] = relationship("LubricantRequirement", back_populates="configuration")
    vin_records: Mapped[list[VehicleVinRecord]] = relationship("VehicleVinRecord", back_populates="configuration")


class VehicleVinRecord(Base):
    __tablename__ = "vehicle_vin_records"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    vin: Mapped[str] = mapped_column(String(17), unique=True, nullable=False, index=True)
    configuration_id: Mapped[Optional[str]] = mapped_column(ForeignKey("vehicle_configurations.id"), nullable=True)
    raw_decode: Mapped[Optional[dict]] = mapped_column(JSONB)
    decode_source: Mapped[Optional[str]] = mapped_column(String(100))
    confidence: Mapped[Optional[str]] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    configuration: Mapped[Optional[VehicleConfiguration]] = relationship("VehicleConfiguration", back_populates="vin_records")


class VehicleComponent(Base):
    __tablename__ = "vehicle_components"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    code: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    name_en: Mapped[str] = mapped_column(String(255), nullable=False)
    name_ar: Mapped[str] = mapped_column(String(255), nullable=False)

    lubricant_requirements: Mapped[list[LubricantRequirement]] = relationship("LubricantRequirement", back_populates="component")


class LubricantRequirement(Base):
    __tablename__ = "lubricant_requirements"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    configuration_id: Mapped[str] = mapped_column(ForeignKey("vehicle_configurations.id"), nullable=False)
    component_id: Mapped[str] = mapped_column(ForeignKey("vehicle_components.id"), nullable=False)
    viscosity: Mapped[Optional[str]] = mapped_column(String(50))
    api_spec: Mapped[Optional[str]] = mapped_column(String(100))
    acea_spec: Mapped[Optional[str]] = mapped_column(String(100))
    ilsac_spec: Mapped[Optional[str]] = mapped_column(String(100))
    jaso_spec: Mapped[Optional[str]] = mapped_column(String(100))
    oem_approval: Mapped[Optional[str]] = mapped_column(String(255))
    capacity_with_filter_l: Mapped[Optional[float]] = mapped_column(Float)
    capacity_without_filter_l: Mapped[Optional[float]] = mapped_column(Float)
    service_interval_km: Mapped[Optional[int]] = mapped_column(Integer)
    notes: Mapped[Optional[str]] = mapped_column(Text)
    verified: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    source_id: Mapped[str] = mapped_column(ForeignKey("data_sources.id"), nullable=False)

    configuration: Mapped[VehicleConfiguration] = relationship("VehicleConfiguration", back_populates="lubricant_requirements")
    component: Mapped[VehicleComponent] = relationship("VehicleComponent", back_populates="lubricant_requirements")
    source: Mapped[DataSource] = relationship("DataSource")

    __table_args__ = (
        UniqueConstraint("configuration_id", "component_id", name="uq_lubricant_req_config_component"),
        Index("ix_lubricant_requirements_config_component", "configuration_id", "component_id"),
    )


class LubricantBrand(Base):
    __tablename__ = "lubricant_brands"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    country: Mapped[Optional[str]] = mapped_column(String(100))

    products: Mapped[list[LubricantProduct]] = relationship("LubricantProduct", back_populates="brand")


class LubricantProduct(Base):
    __tablename__ = "lubricant_products"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    brand_id: Mapped[str] = mapped_column(ForeignKey("lubricant_brands.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(50), nullable=False)
    viscosity: Mapped[Optional[str]] = mapped_column(String(50))
    api_spec: Mapped[Optional[str]] = mapped_column(String(100))
    acea_spec: Mapped[Optional[str]] = mapped_column(String(100))
    ilsac_spec: Mapped[Optional[str]] = mapped_column(String(100))
    jaso_spec: Mapped[Optional[str]] = mapped_column(String(100))
    oem_approvals: Mapped[Optional[dict]] = mapped_column(JSONB)
    description: Mapped[Optional[str]] = mapped_column(Text)
    tds_url: Mapped[Optional[str]] = mapped_column(String(1024))
    source_id: Mapped[str] = mapped_column(ForeignKey("data_sources.id"), nullable=False)
    last_verified_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))

    brand: Mapped[LubricantBrand] = relationship("LubricantBrand", back_populates="products")
    approvals: Mapped[list[LubricantProductApproval]] = relationship("LubricantProductApproval", back_populates="product")
    source: Mapped[DataSource] = relationship("DataSource")


class LubricantProductApproval(Base):
    __tablename__ = "lubricant_product_approvals"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    product_id: Mapped[str] = mapped_column(ForeignKey("lubricant_products.id"), nullable=False)
    approval_code: Mapped[str] = mapped_column(String(255), nullable=False)
    evidence_url: Mapped[Optional[str]] = mapped_column(String(1024))
    verified_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))

    product: Mapped[LubricantProduct] = relationship("LubricantProduct", back_populates="approvals")


class SearchHistory(Base):
    __tablename__ = "search_history"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    vin: Mapped[str] = mapped_column(String(17), nullable=False)
    configuration_id: Mapped[Optional[str]] = mapped_column(ForeignKey("vehicle_configurations.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    audit_logs: Mapped[list[AuditLog]] = relationship("AuditLog", back_populates="user")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=_uuid)
    user_id: Mapped[Optional[str]] = mapped_column(ForeignKey("users.id"), nullable=True)
    action: Mapped[str] = mapped_column(String(100), nullable=False)
    entity: Mapped[str] = mapped_column(String(100), nullable=False)
    entity_id: Mapped[Optional[str]] = mapped_column(String(255))
    payload: Mapped[Optional[dict]] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user: Mapped[Optional[User]] = relationship("User", back_populates="audit_logs")

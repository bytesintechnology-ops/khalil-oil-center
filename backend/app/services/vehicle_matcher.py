"""Match decoded VIN data against database vehicle configurations."""
from __future__ import annotations
from typing import Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import (
    Manufacturer, VehicleModel, VehicleGeneration,
    VehicleConfiguration, VehicleComponent, LubricantRequirement,
)
from app.schemas import DecodedVehicle, ComponentOut


async def find_configuration(
    db: AsyncSession, decoded: DecodedVehicle
) -> tuple[Optional[str], str, list[str]]:
    """
    Returns (configuration_id, confidence, notes).
    confidence: "high" | "medium" | "low"
    """
    notes: list[str] = []

    if not decoded.make or not decoded.model or not decoded.year:
        notes.append("Insufficient data from VIN decoder to match a configuration.")
        return None, "low", notes

    year = int(decoded.year) if decoded.year and decoded.year.isdigit() else None

    # Find manufacturer
    result = await db.execute(
        select(Manufacturer).where(
            Manufacturer.name.ilike(f"%{decoded.make}%")
        )
    )
    manufacturer = result.scalar_one_or_none()
    if not manufacturer:
        notes.append(f"Manufacturer '{decoded.make}' not found in database.")
        return None, "low", notes

    # Find model
    result = await db.execute(
        select(VehicleModel).where(
            and_(
                VehicleModel.manufacturer_id == manufacturer.id,
                VehicleModel.name.ilike(f"%{decoded.model}%"),
            )
        )
    )
    vehicle_model = result.scalar_one_or_none()
    if not vehicle_model:
        notes.append(f"Model '{decoded.model}' not found for manufacturer '{decoded.make}'.")
        return None, "low", notes

    # Find generation by year
    gen_query = select(VehicleGeneration).where(
        VehicleGeneration.model_id == vehicle_model.id
    )
    if year:
        gen_query = gen_query.where(
            and_(
                VehicleGeneration.year_start <= year,
                (VehicleGeneration.year_end >= year) | (VehicleGeneration.year_end.is_(None)),
            )
        )
    result = await db.execute(gen_query)
    generations = result.scalars().all()

    if not generations:
        notes.append(f"No generation found for {decoded.make} {decoded.model} year {decoded.year}.")
        return None, "low", notes

    # Find configurations for all matching generations
    gen_ids = [g.id for g in generations]
    result = await db.execute(
        select(VehicleConfiguration)
        .where(VehicleConfiguration.generation_id.in_(gen_ids))
        .options(
            selectinload(VehicleConfiguration.engine),
            selectinload(VehicleConfiguration.transmission),
        )
    )
    configurations = result.scalars().all()

    if not configurations:
        notes.append("No configurations found for matched generation.")
        return None, "low", notes

    if len(configurations) == 1:
        return configurations[0].id, "high", notes

    # Try to narrow by engine displacement
    if decoded.engine_displacement_l:
        try:
            disp = float(decoded.engine_displacement_l)
            filtered = [
                c for c in configurations
                if c.engine and c.engine.displacement_l and abs(c.engine.displacement_l - disp) < 0.2
            ]
            if len(filtered) == 1:
                return filtered[0].id, "high", notes
            if len(filtered) > 1:
                # Check for transmission ambiguity
                trans_types = {c.transmission.type for c in filtered if c.transmission}
                if len(trans_types) > 1 and not decoded.transmission_style:
                    notes.append("Ambiguous configuration — please confirm transmission.")
                    return None, "low", notes
                return filtered[0].id, "medium", notes
        except (ValueError, TypeError):
            pass

    # Ambiguous - return first with medium confidence but warn
    notes.append(f"Multiple configurations possible ({len(configurations)}). Returning closest match.")
    return configurations[0].id, "medium", notes


async def get_components_for_config(
    db: AsyncSession, configuration_id: str
) -> list[ComponentOut]:
    """Return all components that have lubricant requirements for this config."""
    result = await db.execute(
        select(VehicleComponent)
        .join(LubricantRequirement, LubricantRequirement.component_id == VehicleComponent.id)
        .where(LubricantRequirement.configuration_id == configuration_id)
        .distinct()
    )
    components = result.scalars().all()
    return [ComponentOut.model_validate(c) for c in components]

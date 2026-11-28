from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import RecommendationResponse
from app.services.recommendation_engine import get_recommendations

router = APIRouter(prefix="/api/recommendations", tags=["recommendations"])


@router.get("/{config_id}/{component_code}", response_model=RecommendationResponse)
async def recommendations(
    config_id: str,
    component_code: str,
    db: AsyncSession = Depends(get_db),
):
    from sqlalchemy import select
    from app.models import VehicleConfiguration

    result = await db.execute(
        select(VehicleConfiguration).where(VehicleConfiguration.id == config_id)
    )
    config = result.scalar_one_or_none()
    if not config:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Configuration not identified")

    return await get_recommendations(db, config_id, component_code)

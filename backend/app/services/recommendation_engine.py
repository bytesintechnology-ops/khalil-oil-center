"""Recommendation engine: match lubricant products to vehicle requirements."""
from __future__ import annotations
from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import (
    LubricantRequirement, LubricantProduct, VehicleComponent,
    LubricantBrand, LubricantProductApproval,
)
from app.schemas import RequirementOut, ProductOut, ProductApprovalOut, RecommendationResponse

# API service category rank — higher is better
API_RANKS: dict[str, int] = {
    "SA": 0, "SB": 1, "SC": 2, "SD": 3, "SE": 4,
    "SF": 5, "SG": 6, "SH": 7, "SJ": 8, "SL": 9,
    "SM": 10, "SN": 11, "SP": 12,
}


def _parse_api_rank(api_str: Optional[str]) -> int:
    """Return the highest API rank found in the string, e.g. 'SN/SP' → 12."""
    if not api_str:
        return -1
    best = -1
    for token in api_str.upper().replace(",", "/").split("/"):
        token = token.strip()
        rank = API_RANKS.get(token, -1)
        if rank > best:
            best = rank
    return best


def _viscosity_matches(product_visc: Optional[str], req_visc: Optional[str]) -> bool:
    if not req_visc:
        return True
    if not product_visc:
        return False
    # Support alternatives: "5W-30/5W-40" or "5W-30 alternative 10W-30"
    alternatives = [v.strip() for v in req_visc.replace("alternative", "/").split("/")]
    product_v = product_visc.strip().upper()
    return any(product_v == alt.upper() for alt in alternatives)


def _api_matches(product_api: Optional[str], req_api: Optional[str]) -> bool:
    if not req_api:
        return True
    product_rank = _parse_api_rank(product_api)
    required_rank = _parse_api_rank(req_api)
    if required_rank == -1:
        return True
    return product_rank >= required_rank


def _acea_matches(product_acea: Optional[str], req_acea: Optional[str]) -> bool:
    if not req_acea:
        return True
    if not product_acea:
        return False
    # Requirement must be a substring of the product's ACEA string (case-insensitive)
    for req_class in [r.strip() for r in req_acea.split("/")]:
        if req_class.upper() in product_acea.upper():
            return True
    return False


def _oem_matches(approvals: list[LubricantProductApproval], req_oem: Optional[str]) -> bool:
    if not req_oem:
        return True
    for approval in approvals:
        if req_oem.upper() in approval.approval_code.upper():
            return True
    return False


async def get_recommendations(
    db: AsyncSession,
    configuration_id: str,
    component_code: str,
) -> RecommendationResponse:
    # Fetch component
    comp_result = await db.execute(
        select(VehicleComponent).where(VehicleComponent.code == component_code)
    )
    component = comp_result.scalar_one_or_none()
    if not component:
        return RecommendationResponse(
            requirement=None,
            products=[],
            warning=f"Component '{component_code}' not found.",
        )

    # Fetch requirement
    req_result = await db.execute(
        select(LubricantRequirement)
        .where(
            LubricantRequirement.configuration_id == configuration_id,
            LubricantRequirement.component_id == component.id,
        )
        .options(selectinload(LubricantRequirement.component))
    )
    requirement = req_result.scalar_one_or_none()

    if not requirement:
        return RecommendationResponse(
            requirement=None,
            products=[],
            warning="No lubricant requirement found for this vehicle and component.",
        )

    req_out = RequirementOut.model_validate(requirement)

    if not requirement.verified:
        return RecommendationResponse(
            requirement=req_out,
            products=[],
            warning=(
                "This requirement is pending verification. No products are recommended "
                "until an administrator verifies it."
            ),
        )

    # Determine product category from component code
    category_map = {
        "ENGINE_OIL": "engine",
        "ATF": "atf",
        "CVT": "cvt",
        "MTF": "mtf",
        "DCT": "dct",
        "DIFFERENTIAL": "gear",
        "TRANSFER_CASE": "gear",
        "COOLANT": "coolant",
        "BRAKE_FLUID": "brake",
        "POWER_STEERING": "power_steering",
    }
    category = category_map.get(component_code.upper())

    # Fetch matching products
    product_query = (
        select(LubricantProduct)
        .options(
            selectinload(LubricantProduct.brand),
            selectinload(LubricantProduct.approvals),
        )
    )
    if category:
        product_query = product_query.where(LubricantProduct.category == category)

    prod_result = await db.execute(product_query)
    all_products = prod_result.scalars().all()

    matched: list[ProductOut] = []

    for product in all_products:
        reasons: list[str] = []
        visc_ok = _viscosity_matches(product.viscosity, requirement.viscosity)
        api_ok = _api_matches(product.api_spec, requirement.api_spec)
        acea_ok = _acea_matches(product.acea_spec, requirement.acea_spec)
        oem_ok = _oem_matches(product.approvals, requirement.oem_approval)

        # Determine eligibility
        if not visc_ok:
            continue
        if not api_ok:
            continue
        if requirement.acea_spec and not acea_ok:
            continue
        if requirement.oem_approval and not oem_ok:
            continue

        # Build reasons
        if requirement.viscosity:
            reasons.append(f"Correct viscosity: {requirement.viscosity}")
        if requirement.api_spec:
            req_rank = _parse_api_rank(requirement.api_spec)
            prod_rank = _parse_api_rank(product.api_spec)
            req_name = requirement.api_spec
            prod_name = product.api_spec or "unknown"
            if prod_rank > req_rank:
                reasons.append(f"API {prod_name} meets or exceeds {req_name}")
            else:
                reasons.append(f"API {prod_name} matches {req_name}")
        if requirement.acea_spec and acea_ok:
            reasons.append(f"ACEA {product.acea_spec} contains required {requirement.acea_spec}")
        if requirement.oem_approval:
            matching_approval = next(
                (a for a in product.approvals if requirement.oem_approval.upper() in a.approval_code.upper()),
                None,
            )
            if matching_approval:
                reasons.append(f"OEM approval {matching_approval.approval_code} verified")

        # Determine status
        oem_required = bool(requirement.oem_approval)
        oem_matched = _oem_matches(product.approvals, requirement.oem_approval)
        if oem_required and oem_matched:
            status = "OFFICIALLY_APPROVED"
        else:
            status = "SPECIFICATION_MATCH"

        matched.append(
            ProductOut(
                id=product.id,
                brand_name=product.brand.name,
                name=product.name,
                category=product.category,
                viscosity=product.viscosity,
                api_spec=product.api_spec,
                acea_spec=product.acea_spec,
                ilsac_spec=product.ilsac_spec,
                jaso_spec=product.jaso_spec,
                tds_url=product.tds_url,
                status=status,
                reasons=reasons,
                approvals=[
                    ProductApprovalOut(
                        approval_code=a.approval_code,
                        evidence_url=a.evidence_url,
                    )
                    for a in product.approvals
                ],
            )
        )

    # Sort: OFFICIALLY_APPROVED first
    matched.sort(key=lambda p: (0 if p.status == "OFFICIALLY_APPROVED" else 1))

    return RecommendationResponse(requirement=req_out, products=matched)

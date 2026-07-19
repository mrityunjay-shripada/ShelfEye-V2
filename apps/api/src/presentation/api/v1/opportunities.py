"""Opportunity endpoints + deterministic score retrieval."""

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.persistence.database import get_db
from src.infrastructure.persistence.models import OpportunityModel, OpportunityScoreModel

router = APIRouter()


class OpportunityCreate(BaseModel):
    account_id: UUID
    name: str = Field(..., min_length=1, max_length=255)
    stage: str = "prospecting"
    amount: float | None = None
    currency: str = "USD"
    close_date: str | None = None  # ISO date
    description: str | None = None


class OpportunityResponse(BaseModel):
    id: UUID
    tenant_id: UUID
    account_id: UUID
    name: str
    stage: str
    amount: float | None
    currency: str
    probability: float | None
    status: str | None = None

    model_config = {"from_attributes": True}


class ScoreResponse(BaseModel):
    score_type: str
    value: float
    factors: dict
    model_version: str
    calculated_at: str

    model_config = {"from_attributes": True}


@router.get("", response_model=list[OpportunityResponse])
async def list_opportunities(
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    offset = (page - 1) * page_size
    result = await db.execute(
        select(OpportunityModel).offset(offset).limit(page_size).order_by(OpportunityModel.created_at.desc())
    )
    return result.scalars().all()


@router.post("", response_model=OpportunityResponse, status_code=status.HTTP_201_CREATED)
async def create_opportunity(
    payload: OpportunityCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    from uuid import UUID as UUIDType
    from src.core.config import get_settings
    from datetime import date as date_type

    settings = get_settings()
    close_date = date_type.fromisoformat(payload.close_date) if payload.close_date else None

    opp = OpportunityModel(
        tenant_id=UUIDType(settings.default_tenant_id),
        account_id=payload.account_id,
        name=payload.name,
        stage=payload.stage,
        amount=payload.amount,
        currency=payload.currency,
        close_date=close_date,
        description=payload.description,
    )
    db.add(opp)
    await db.flush()
    await db.refresh(opp)

    # TODO: emit OpportunityCreated domain event → Analytics service recalculates scores
    return opp


@router.get("/{opportunity_id}/scores", response_model=list[ScoreResponse])
async def get_opportunity_scores(
    opportunity_id: UUID,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    """Return the latest deterministic scores for an opportunity.

    These scores are calculated by the Analytics domain service.
    LLMs only explain them; they never write to this endpoint.
    """
    result = await db.execute(
        select(OpportunityScoreModel)
        .where(OpportunityScoreModel.opportunity_id == opportunity_id)
        .order_by(OpportunityScoreModel.calculated_at.desc())
    )
    scores = result.scalars().all()
    return scores

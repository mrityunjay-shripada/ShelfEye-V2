"""Account endpoints (CRM bounded context)."""

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.persistence.database import get_db
from src.infrastructure.persistence.models import AccountModel

router = APIRouter()


class AccountCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    industry: str | None = None
    account_type: str = "customer"
    annual_revenue: float | None = None
    website: str | None = None


class AccountResponse(BaseModel):
    id: UUID
    tenant_id: UUID
    name: str
    industry: str | None
    account_type: str
    status: str
    annual_revenue: float | None
    website: str | None

    model_config = {"from_attributes": True}


class AccountListResponse(BaseModel):
    items: list[AccountResponse]
    total: int
    page: int
    page_size: int


@router.get("", response_model=AccountListResponse)
async def list_accounts(
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    # TODO: inject current tenant from JWT and apply RLS / filter
):
    """List accounts for the current tenant (placeholder – auth middleware pending)."""
    offset = (page - 1) * page_size
    total_result = await db.execute(select(func.count()).select_from(AccountModel))
    total = total_result.scalar() or 0

    result = await db.execute(
        select(AccountModel).offset(offset).limit(page_size).order_by(AccountModel.name)
    )
    accounts = result.scalars().all()
    return AccountListResponse(
        items=accounts,
        total=total,
        page=page,
        page_size=page_size,
    )


@router.post("", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
async def create_account(
    payload: AccountCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    # TODO: tenant_id from JWT
):
    """Create a new account (placeholder tenant)."""
    from uuid import UUID as UUIDType
    from src.core.config import get_settings

    settings = get_settings()
    account = AccountModel(
        tenant_id=UUIDType(settings.default_tenant_id),
        name=payload.name,
        industry=payload.industry,
        account_type=payload.account_type,
        annual_revenue=payload.annual_revenue,
        website=payload.website,
    )
    db.add(account)
    await db.flush()
    await db.refresh(account)
    return account


@router.get("/{account_id}", response_model=AccountResponse)
async def get_account(
    account_id: UUID,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    result = await db.execute(select(AccountModel).where(AccountModel.id == account_id))
    account = result.scalar_one_or_none()
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
    return account

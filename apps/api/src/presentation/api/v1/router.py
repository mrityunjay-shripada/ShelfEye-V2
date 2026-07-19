"""API v1 router – aggregates all bounded-context routers."""

from fastapi import APIRouter

from src.presentation.api.v1 import auth, accounts, opportunities, health

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(accounts.router, prefix="/accounts", tags=["CRM – Accounts"])
api_router.include_router(opportunities.router, prefix="/opportunities", tags=["CRM – Opportunities"])

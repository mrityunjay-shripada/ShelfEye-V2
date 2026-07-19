"""Development seed data for ShelfEye V2.

Run from apps/api with the virtualenv activated:
  python ../../scripts/seed_dev.py
"""
import asyncio
import sys
from pathlib import Path
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apps" / "api"))

from src.core.security import get_password_hash
from src.infrastructure.persistence.database import AsyncSessionLocal, engine, Base
from src.infrastructure.persistence.models import (
    TenantModel,
    UserModel,
    AccountModel,
    OpportunityModel,
    OpportunityScoreModel,
)
from src.domain.services.scoring import (
    calculate_win_probability,
    calculate_opportunity_score,
    calculate_revenue_risk,
)


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        # Tenant
        tenant_id = UUID("00000000-0000-0000-0000-000000000001")
        tenant = TenantModel(
            id=tenant_id,
            name="Acme Retail Group",
            slug="acme-retail",
            region="us-east-1",
        )
        session.add(tenant)

        # User
        user = UserModel(
            tenant_id=tenant_id,
            email="kam@acme.example.com",
            hashed_password=get_password_hash("Password123!"),
            full_name="Alex Morgan",
            roles=["key_account_manager", "sales"],
            is_active=True,
        )
        session.add(user)
        await session.flush()

        # Accounts
        accounts_data = [
            {"name": "GlobalMart Inc.", "industry": "Grocery", "annual_revenue": 4_500_000_000},
            {"name": "FreshCo Retail", "industry": "Grocery", "annual_revenue": 890_000_000},
            {"name": "ValueChain Stores", "industry": "Discount", "annual_revenue": 1_200_000_000},
        ]
        accounts = []
        for data in accounts_data:
            acc = AccountModel(tenant_id=tenant_id, **data)
            session.add(acc)
            accounts.append(acc)
        await session.flush()

        # Opportunities + deterministic scores
        opps_data = [
            {
                "account": accounts[0],
                "name": "National Rollout – Beverage",
                "stage": "negotiation",
                "amount": 2_400_000,
                "has_sponsor": True,
                "relationship": 0.85,
                "competitors": 1,
            },
            {
                "account": accounts[1],
                "name": "Category Expansion Q3",
                "stage": "proposal",
                "amount": 1_100_000,
                "has_sponsor": False,
                "relationship": 0.55,
                "competitors": 2,
            },
            {
                "account": accounts[2],
                "name": "Private Label Partnership",
                "stage": "qualification",
                "amount": 890_000,
                "has_sponsor": False,
                "relationship": 0.35,
                "competitors": 3,
            },
        ]

        for od in opps_data:
            opp = OpportunityModel(
                tenant_id=tenant_id,
                account_id=od["account"].id,
                name=od["name"],
                stage=od["stage"],
                amount=od["amount"],
                currency="USD",
            )
            session.add(opp)
            await session.flush()

            win = calculate_win_probability(
                stage=od["stage"],
                amount=od["amount"],
                days_to_close=45,
                has_executive_sponsor=od["has_sponsor"],
                competitor_count=od["competitors"],
                relationship_strength=od["relationship"],
            )
            score = calculate_opportunity_score(
                win_probability=win.value,
                amount=od["amount"],
                strategic_fit=0.7 if od["account"].name.startswith("Global") else 0.5,
                urgency=0.6,
            )
            risk = calculate_revenue_risk(
                win_probability=win.value,
                days_in_stage=30,
                stage=od["stage"],
                has_recent_activity=True,
            )

            for s in (win, score, risk):
                session.add(
                    OpportunityScoreModel(
                        tenant_id=tenant_id,
                        opportunity_id=opp.id,
                        score_type=s.score_type,
                        value=s.value,
                        factors=s.factors,
                        model_version=s.model_version,
                    )
                )

        await session.commit()
        print("Seed completed successfully.")
        print("  Tenant : Acme Retail Group")
        print("  User   : kam@acme.example.com / Password123!")
        print("  Accounts & Opportunities with deterministic scores created.")


if __name__ == "__main__":
    asyncio.run(seed())

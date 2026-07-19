"""Deterministic Sales Intelligence scoring engines.

IMPORTANT ARCHITECTURAL RULE
----------------------------
These pure functions (and their future ML-assisted but still deterministic
variants) are the *only* place where Opportunity Score, Revenue Risk,
Customer Health, Growth Potential, Expansion Probability and Win Probability
are calculated.

LLMs / Generative AI agents are strictly forbidden from calculating or
overwriting these values. They may only:
  - read the scores and the contributing factors
  - produce natural-language explanations
  - generate recommended next actions
  - create narratives for executives

Every score must be versioned and fully auditable.
"""

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any
from uuid import UUID


@dataclass(frozen=True)
class ScoreResult:
    score_type: str
    value: float  # typically 0.0 – 1.0 or 0 – 100 depending on type
    factors: dict[str, Any]
    model_version: str = "v1.0.0"
    calculated_at: datetime = None

    def __post_init__(self):
        if self.calculated_at is None:
            object.__setattr__(self, "calculated_at", datetime.utcnow())


def calculate_win_probability(
    stage: str,
    amount: Decimal | float | None,
    days_to_close: int | None,
    has_executive_sponsor: bool = False,
    competitor_count: int = 0,
    relationship_strength: float = 0.5,  # 0–1
) -> ScoreResult:
    """Simple transparent rule-based win probability (placeholder for real model)."""
    stage_weights = {
        "prospecting": 0.10,
        "qualification": 0.25,
        "needs_analysis": 0.40,
        "proposal": 0.55,
        "negotiation": 0.70,
        "closed_won": 1.0,
        "closed_lost": 0.0,
    }
    base = stage_weights.get(stage.lower(), 0.15)

    factors: dict[str, Any] = {
        "stage": stage,
        "stage_base_probability": base,
    }

    # Adjustments
    adjustment = 0.0
    if has_executive_sponsor:
        adjustment += 0.12
        factors["executive_sponsor"] = "+0.12"
    if competitor_count == 0:
        adjustment += 0.08
        factors["no_competitors"] = "+0.08"
    elif competitor_count >= 3:
        adjustment -= 0.10
        factors["high_competition"] = "-0.10"

    if relationship_strength >= 0.8:
        adjustment += 0.10
        factors["strong_relationship"] = "+0.10"
    elif relationship_strength <= 0.3:
        adjustment -= 0.08
        factors["weak_relationship"] = "-0.08"

    if days_to_close is not None and days_to_close < 30 and stage in ("proposal", "negotiation"):
        adjustment += 0.05
        factors["near_term_close"] = "+0.05"

    value = max(0.0, min(1.0, base + adjustment))
    factors["final_adjustment"] = round(adjustment, 3)
    factors["final_value"] = round(value, 3)

    return ScoreResult(
        score_type="win_probability",
        value=round(value, 4),
        factors=factors,
        model_version="v1.0.0-rules",
    )


def calculate_opportunity_score(
    win_probability: float,
    amount: Decimal | float | None,
    strategic_fit: float = 0.5,  # 0–1
    urgency: float = 0.5,
) -> ScoreResult:
    """Composite opportunity prioritization score (0–100)."""
    amount_factor = 0.0
    if amount:
        # Simple log-scaled size factor (placeholder)
        amt = float(amount)
        if amt >= 1_000_000:
            amount_factor = 1.0
        elif amt >= 250_000:
            amount_factor = 0.75
        elif amt >= 50_000:
            amount_factor = 0.5
        else:
            amount_factor = 0.25

    # Weighted combination
    raw = (
        0.40 * win_probability
        + 0.25 * amount_factor
        + 0.20 * strategic_fit
        + 0.15 * urgency
    )
    value = round(raw * 100, 2)

    factors = {
        "win_probability": win_probability,
        "amount_factor": amount_factor,
        "strategic_fit": strategic_fit,
        "urgency": urgency,
        "weights": {"win_prob": 0.40, "amount": 0.25, "fit": 0.20, "urgency": 0.15},
    }

    return ScoreResult(
        score_type="opportunity_score",
        value=value,
        factors=factors,
        model_version="v1.0.0-rules",
    )


def calculate_revenue_risk(
    win_probability: float,
    days_in_stage: int,
    stage: str,
    has_recent_activity: bool = True,
) -> ScoreResult:
    """Simple revenue risk indicator (0 = low risk, 1 = high risk)."""
    risk = 1.0 - win_probability

    if days_in_stage > 60 and stage not in ("closed_won", "closed_lost"):
        risk = min(1.0, risk + 0.15)
    if not has_recent_activity:
        risk = min(1.0, risk + 0.20)

    factors = {
        "base_from_win_prob": 1.0 - win_probability,
        "stale_stage_penalty": 0.15 if days_in_stage > 60 else 0.0,
        "no_recent_activity_penalty": 0.20 if not has_recent_activity else 0.0,
    }

    return ScoreResult(
        score_type="revenue_risk",
        value=round(risk, 4),
        factors=factors,
        model_version="v1.0.0-rules",
    )

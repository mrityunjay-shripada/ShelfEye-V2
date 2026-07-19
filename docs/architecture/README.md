# Architecture Documentation

The full architecture baseline for ShelfEye V2 is maintained in the project root documentation and in the original Architecture Decision package.

Key principles enforced in code:

1. Deterministic scoring lives in `src/domain/services/scoring.py` (and future Analytics service). LLMs never write scores.
2. Every generative response must carry citations, confidence and reasoning.
3. Multi-tenancy is enforced via `tenant_id` + PostgreSQL RLS.
4. Bounded contexts communicate via events or well-defined application services only.

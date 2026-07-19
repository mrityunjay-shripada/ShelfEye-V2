# ADR-001: FastAPI as the backend framework

## Status
Accepted

## Context
We need a high-performance, async-capable, strongly-typed API framework that generates OpenAPI documentation automatically and integrates well with Pydantic and modern Python data/AI tooling.

## Decision
Use FastAPI + Pydantic v2 + SQLAlchemy 2.0 (async).

## Consequences
- Excellent developer experience and automatic OpenAPI
- Native async for high-concurrency RAG and scoring workloads
- Strong typing reduces entire classes of runtime errors
- Large talent pool familiar with the stack

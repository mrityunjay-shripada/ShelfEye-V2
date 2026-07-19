# ShelfEye V2

**Enterprise Retail Intelligence Platform**

[![License: MIT](https://img.shields.io/badge/License-MIT-teal.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-19-61DAFB.svg)](https://react.dev)
[![Architecture](https://img.shields.io/badge/Architecture-DDD%20%2B%20Clean-orange.svg)](#architecture)

> A production-oriented foundation for a multi-tenant Retail Intelligence Platform that unifies CRM, Knowledge Management, deterministic Sales Intelligence, and Responsible Generative AI.

---

## Overview

ShelfEye is designed as the kind of system a consulting firm (ZS, Accenture, Deloitte, AWS Professional Services) would propose to a Fortune 500 retail or FMCG organization.

It is **not** a chatbot wrapper or an MVP demo. It is structured as a long-lived enterprise platform with:

- Domain-Driven Design and clear bounded contexts
- Clean Architecture
- Deterministic scoring engines (LLMs never calculate scores)
- Enterprise RAG with citations, groundedness, and permission awareness
- Multi-tenancy with PostgreSQL Row-Level Security
- Full observability, FinOps awareness, and security-by-design

### Core Principle

**LLMs explain. Rules decide.**

All Opportunity Score, Revenue Risk, Customer Health, Growth Potential, Expansion Probability, and Win Probability values are calculated by transparent, versioned, testable domain services. Generative AI only produces explanations, narratives, and recommendations — always with citations and confidence scores.

---

## Architecture Highlights

| Concern                    | Approach                                      |
|---------------------------|-----------------------------------------------|
| Backend                   | FastAPI + Pydantic v2 + SQLAlchemy 2 (async)  |
| Frontend                  | React 19 + TypeScript (Vite)                  |
| Database                  | PostgreSQL + Row-Level Security               |
| Auth                      | JWT + RBAC + Territory entitlements           |
| Object Storage            | Amazon S3 (MinIO locally)                     |
| Embeddings / LLM          | Amazon Titan + Amazon Bedrock                 |
| Vector Store              | FAISS (dev) → Amazon OpenSearch (prod)        |
| Compute (prod)            | Amazon ECS Fargate                            |
| Observability             | OpenTelemetry + CloudWatch                    |

**Bounded Contexts**  
Identity · CRM · Knowledge · AI · Analytics · Reporting · Administration · Notifications · Integration

---

## Project Structure

```
shelfeye/
├── apps/
│   ├── api/                 # FastAPI application (Clean Architecture)
│   └── web/                 # React + TypeScript SPA
├── services/                # Bounded context packages (future extraction)
├── packages/                # Shared domain & contracts
├── infrastructure/
│   ├── docker/
│   └── terraform/
├── prompts/                 # Versioned prompt registry
├── evaluations/             # AI evaluation harness
├── docs/
│   ├── adr/                 # Architecture Decision Records
│   └── architecture/
├── scripts/                 # Seed & utility scripts
├── docker-compose.yml
└── Makefile
```

---

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.12+
- Node.js 20+

### 1. Clone & configure
```bash
git clone https://github.com/<your-username>/shelfeye-v2.git
cd shelfeye-v2
cp .env.example .env
```

### 2. Start infrastructure
```bash
docker compose up -d
```

### 3. Backend
```bash
cd apps/api
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python ../../scripts/seed_dev.py   # Creates demo tenant, user & scored opportunities
uvicorn src.main:app --reload
```

### 4. Frontend
```bash
cd apps/web
npm install
npm run dev
```

### Access
| Service        | URL                          |
|----------------|------------------------------|
| Web UI         | http://localhost:5173        |
| API Docs       | http://localhost:8000/docs   |
| MinIO Console  | http://localhost:9001        |

**Demo credentials**  
`kam@acme.example.com` / `Password123!`

---

## Key Features Implemented (Phase 1 Foundation)

- Multi-tenant data model with `tenant_id` on every table
- JWT authentication + role claims
- Account & Opportunity CRUD
- **Deterministic scoring engines** (win probability, opportunity score, revenue risk) with full factor transparency
- React enterprise shell with dashboard, navigation, and AI Copilot placeholder
- Docker Compose for local PostgreSQL + MinIO
- Alembic-ready migration structure
- Architecture Decision Records

## Intentionally Deferred (Later Phases)

- Full RAG pipeline & document ingestion
- Specialized AI Agents + orchestration
- Salesforce / SAP connectors
- Human approval workflows
- Production-grade RLS policies & territory enforcement
- CI/CD, observability dashboards, FinOps controls

---

## Design Decisions

See [`docs/adr/`](docs/adr/) for Architecture Decision Records, including:

- Why FastAPI
- Why PostgreSQL + RLS
- Why Amazon Bedrock
- Why OpenSearch over Pinecone
- Why RAG instead of fine-tuning
- Why Clean Architecture + DDD

---

## Status

**Phase 1 – Foundation** (in progress)

This repository is a living architecture baseline. It is suitable for portfolio demonstration, technical discussions, and as a starting point for a real enterprise engagement. It is **not** production-ready.

---

## License

MIT License – see [LICENSE](LICENSE)

---

Built with a focus on clarity, governance, and long-term maintainability.

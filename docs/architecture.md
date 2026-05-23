# Architecture Overview

## System Design

The Medical Device Inventory System follows a **three-tier architecture**:

```
[React Frontend] ──HTTP/REST──> [FastAPI Backend] ──ORM──> [PostgreSQL DB]
```

## Backend (FastAPI)

### Directory Structure

```
backend/app/
├── api/v1/endpoints/   # HTTP route handlers (thin layer)
├── core/               # Cross-cutting concerns
│   ├── config.py       # Pydantic settings from env vars
│   ├── database.py     # SQLAlchemy engine & session
│   ├── deps.py         # FastAPI dependency injection
│   └── security.py     # JWT auth helpers
├── models/             # SQLAlchemy ORM models (DB schema)
├── schemas/            # Pydantic models (API contract)
└── services/           # Business logic (repository pattern)
```

### Design Patterns

- **Service Layer Pattern**: All business logic lives in `services/`, endpoints are thin wrappers
- **Dependency Injection**: `Depends()` for DB sessions, auth, pagination
- **Repository Pattern**: Services abstract all DB queries
- **Schema Separation**: Separate `Create`, `Update`, `Response` schemas per resource

## Frontend (React + TypeScript)

```
frontend/src/
├── components/    # Reusable UI components (Button, Modal, Table...)
├── pages/         # Route-level page components
├── hooks/         # Custom React hooks (useDevices, useInventory...)
├── services/      # Axios API client, typed by schema
└── types/         # TypeScript interfaces mirroring backend schemas
```

## Data Flow

```
User Action
  → React Component (page)
  → Custom Hook (state management)
  → API Service (axios call)
  → FastAPI Endpoint (route)
  → Service Layer (business logic)
  → SQLAlchemy Model (DB query)
  → Response → JSON → Frontend
```

## Security

- JWT Bearer tokens (HS256) for authentication
- Role-based access control: `admin`, `staff`, `viewer`
- CORS restricted to frontend origins
- Secrets loaded from environment variables (never committed)

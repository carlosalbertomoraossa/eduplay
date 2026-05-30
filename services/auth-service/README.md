# auth-service

Microservicio de autenticación de EduPlay.

**Spec**: [`/specs/domains/auth/spec.md`](../../../../specs/domains/auth/spec.md)  
**Contrato API**: [`/specs/apis/auth-service.openapi.yaml`](../../../../specs/apis/auth-service.openapi.yaml)  
**Eventos**: [`/specs/events/asyncapi.yaml`](../../../../specs/events/asyncapi.yaml)

## Estructura

```
app/
├── api/           # Routers FastAPI — capa HTTP
├── domain/        # Entidades y reglas de negocio (sin dependencias externas)
├── application/   # Use cases (orquesta dominio + infraestructura)
├── infrastructure/# Repositorios, DB, Redis, NATS
└── main.py
```

## Levantar localmente

```bash
docker compose up auth-service
```

O directo:
```bash
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8001
```

## Tests

```bash
pytest tests/ -v
```

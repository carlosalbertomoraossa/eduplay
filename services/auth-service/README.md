# auth-service

Microservicio de autenticación de EduPlay.

**Spec**: [`.sdd/implemented/features/domain-auth/technical-specs.md`](../../../../.sdd/implemented/features/domain-auth/technical-specs.md)  
**Contrato API**: [`.sdd/implemented/features/domain-auth/auth-service.openapi.yaml`](../../../../.sdd/implemented/features/domain-auth/auth-service.openapi.yaml)  
**Eventos**: [`.sdd/implemented/features/event-catalog/asyncapi.yaml`](../../../../.sdd/implemented/features/event-catalog/asyncapi.yaml)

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

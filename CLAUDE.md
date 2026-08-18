# eduplay — Backend Microservicios

## Qué es
Backend de EduPlay: microservicios Python/FastAPI que dan servicio a la app Flutter (`eduplay-ft`). Arquitectura event-driven (NATS JetStream), un microservicio por dominio.

## Specs de referencia
Gestionadas con la skill `sddwork` en `.sdd/` (ver también `.sdd/README.md` si existe y `../.sdd/README.md` para el índice completo de specs compartidas entre backend y frontend).

- **Specs compartidas** (dominios, contratos OpenAPI/AsyncAPI, esquema de BD, seguridad, infraestructura, ADRs): `../.sdd/implemented/features/domain-<dominio>/technical-specs.md` y `../.sdd/implemented/decisions/`. Ejemplos: `../.sdd/implemented/features/domain-auth/technical-specs.md` + `auth-service.openapi.yaml` en el mismo folder.
- **Backlog de tareas del backend** (privado de este repo, no mezclar con el del frontend): `.sdd/SPEC_BACKLOG.md`
- **Estado para el frontend** (qué servicio está 🟢/🟡/🔴, qué contrato expone): `.sdd/backend-status.md` — actualizar cuando cambie el estado real de un servicio
- `.sdd/implemented/features/` está **vacío hoy** — no hay specs backend-específicas migradas todavía; `.sdd/work/current/` es donde arranca la próxima feature con `sddwork`

**Importante**: antes de asumir que un servicio está implementado, revisar `.sdd/backend-status.md` — la mayoría de los 8 microservicios solo tienen `app/domain/models.py`, no arrancan.

## Estructura de carpetas
```
services/
  auth-service/         → único con scaffolding más allá de domain/models.py (Dockerfile, alembic/, tests/, pyproject.toml) — pero no arranca hoy (ImportError en app/main.py)
  learning-service/      → solo app/domain/models.py
  gamification-service/  → solo app/domain/models.py
  progress-service/      → solo app/domain/models.py
  notification-service/  → solo app/domain/models.py
  content-service/       → vacío
  analytics-service/     → vacío
  parent-service/        → vacío
```

## Stack
- **Python** 3.12 + **FastAPI**
- **DB**: PostgreSQL + Redis
- **Events**: NATS JetStream
- **Migraciones**: Alembic
- **Tests**: pytest + pytest-cov (umbral 80% en CI)
- **Lint/types**: ruff, mypy

## Convenciones
- Un microservicio por dominio (`services/<nombre>-service/`), estructura interna `domain/` → `application/` → `infrastructure/` → `api/`
- Sin código ni spec sin su spec previa en `.sdd/` (metodología SDD, ver `../CLAUDE.md`)

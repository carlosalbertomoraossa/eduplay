# EduPlay Backend — Backlog de Specs

> Metodología SDD. Los contratos compartidos (ADRs, domain specs, OpenAPI, AsyncAPI, database schema) viven centralizados en `../../.sdd/` (raíz del monorepo, dentro de `EdTech/.sdd/`) — son la fuente de verdad entre back y front. Este backlog es el seguimiento de ejecución **propio del backend**, no se mezcla con el del frontend.
>
> - Tu contraparte (frontend) lee tu estado real en [`backend-status.md`](backend-status.md) — **actualízalo cada vez que cambie el estado real de un servicio** (no basta con marcar aquí, el frontend no lee este archivo).
> - Para saber qué necesita/expone hoy el frontend (qué mocks está usando, qué contrato asume), lee `../../eduplay-ft/.sdd/frontend-status.md`.
> - Decisiones de producto y bloques cross-repo (testing E2E, lanzamiento) están en `../../.sdd/SPEC_BACKLOG.md` (raíz).

**Leyenda de estado**:
- `📋 SPEC LISTA` — spec escrita y aprobada, lista para implementar
- `🔨 EN CURSO` — en implementación activa
- `✅ IMPLEMENTADO` — código existe y pasa tests
- `⏳ PENDIENTE` — spec aún no escrita
- `🚫 BLOQUEADO` — depende de otro ítem sin completar

**Leyenda de dependencia cross-repo**:
- 🔓 **INDEPENDIENTE** — no requiere nada del frontend, se puede ejecutar en cualquier momento
- ⛔ **BLOQUEA A** `<id>` (frontend) — mientras esta tarea no esté hecha, esa tarea del frontend no puede avanzar a integración real

---

## 🔍 Auditoría de realidad — 2026-08-17

Código real auditado contra lo declarado (ver detalle completo en `../../.sdd/SPEC_BACKLOG.md`):

- `learning-service`, `progress-service`, `gamification-service`, `notification-service`: solo existe `app/domain/models.py`. `app/api/`, `app/application/`, `app/infrastructure/` son carpetas vacías (ni `__init__.py`). Sin `alembic/`, `tests/`, `Dockerfile`.
- `auth-service`: tiene más scaffolding (`Dockerfile`, `pyproject.toml`, `app/main.py`) pero **no arranca** — `main.py` importa `app.api.auth_router` y `app.api.children_router`, que no existen (`ImportError`). `application/`, `infrastructure/`, `alembic/`, `tests/` vacíos.
- `content-service`, `parent-service`, `analytics-service`: completamente vacíos, sin `models.py` siquiera.
- `docker-compose.yml` omite `content-service` y `parent-service`; la mayoría de servicios no arrancarían hoy.
- CI backend (`.github/workflows/ci-backend.yml`) existe con contenido real pero fallaría: 0 tests, servicios sin Dockerfile, deploy Railway es un placeholder `echo`.
- Decisión estratégica: `../../.sdd/implemented/decisions/ADR-006-vertical-slice-backend.md` (estado `proposed`) — recomienda un vertical slice de `auth-service` antes de seguir ampliando servicios en anchura.

---

## BLOQUE 1 — Infraestructura base (backend)

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 1.1 | Spec de infraestructura | `../../.sdd/implemented/features/infrastructure/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 1.2 | Docker Compose local (todos los servicios) | `../infrastructure/docker/docker-compose.yml` | ✅ IMPLEMENTADO ⚠️ (omite content-service y parent-service; la mayoría de servicios no arrancarían hoy) | 🔓 INDEPENDIENTE |
| 1.3 | CI/CD — pipeline backend (GitHub Actions) | `../../.github/workflows/ci-backend.yml` | ✅ IMPLEMENTADO ⚠️ (pipeline real pero fallaría hoy: 0 tests backend, servicios sin Dockerfile; deploy Railway es placeholder) | 🔓 INDEPENDIENTE |
| 1.5 | Spec de seguridad general | `../../.sdd/implemented/features/security/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 1.6 | Schema de base de datos | `../../.sdd/implemented/features/database-schema/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 1.7 | AsyncAPI — todos los eventos | `../../.sdd/implemented/features/event-catalog/asyncapi.yaml` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |

*(1.4 — CI Flutter — vive en `../../eduplay-ft/.sdd/SPEC_BACKLOG.md`, es un pipeline del frontend.)*

---

## BLOQUE 2 — Auth Service (prerequisito de todo, ⛔ bloqueante para el frontend)

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 2.1 | Spec dominio auth | `../../.sdd/implemented/features/domain-auth/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 2.2 | OpenAPI auth-service | `../../.sdd/implemented/features/domain-auth/auth-service.openapi.yaml` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 2.3 | Modelos de dominio auth | `services/auth-service/app/domain/models.py` | ✅ IMPLEMENTADO ⚠️ (además hay `Dockerfile`, `pyproject.toml` y `app/main.py`, pero `main.py` importa `app/api/auth.py` y `children.py` que no existen → el servicio no arranca; ver `../../.sdd/implemented/decisions/ADR-006-vertical-slice-backend.md`) | 🔓 INDEPENDIENTE |
| 2.4 | Repositorios auth (Account, ChildProfile, Session) | `services/auth-service/app/infrastructure/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 2.5 | Use cases auth (register, login padre, login niño, refresh) | `services/auth-service/app/application/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 2.6 | Routers FastAPI auth (`app/api/auth.py`, `children.py`) | `services/auth-service/app/api/` | ⏳ PENDIENTE — **arreglar primero el `ImportError` de `main.py`** | 🔓 INDEPENDIENTE |
| 2.7 | Migraciones Alembic auth | `services/auth-service/alembic/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 2.8 | Tests unitarios auth (use cases) | `services/auth-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 2.9 | Tests de integración auth (endpoints) | `services/auth-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 2.10 | Publicar eventos NATS desde auth-service | `services/auth-service/app/infrastructure/events.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 3 — Learning Service (currículo MEN Colombia)

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 3.1 | Spec dominio learning | `../../.sdd/implemented/features/domain-learning/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 3.2 | OpenAPI learning-service | `../../.sdd/implemented/features/domain-learning/learning-service.openapi.yaml` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 3.3 | Modelos de dominio learning | `services/learning-service/app/domain/models.py` | ✅ IMPLEMENTADO | 🔓 INDEPENDIENTE |
| 3.4 | Repositorios learning (Subject, Course, Unit, Lesson, Exercise) | `services/learning-service/app/infrastructure/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 3.5 | Use cases learning (get lesson, submit lesson) | `services/learning-service/app/application/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 3.6 | Routers FastAPI learning | `services/learning-service/app/api/` | ⏳ PENDIENTE | ⛔ BLOQUEA A: `11.8` (frontend, datasource remoto de lecciones) |
| 3.7 | Migraciones Alembic learning | `services/learning-service/alembic/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 3.8 | Seed: contenido Matemáticas 1° (15 lecciones, DBA MEN) | `services/learning-service/seeds/` | ⏳ PENDIENTE — el contenido ya existe en `eduplay-ft/lib/features/lesson/data/curriculum_grade1.dart`, se puede portar directo | 🔓 INDEPENDIENTE |
| 3.9 | Seed: contenido Matemáticas 2° (15 lecciones) | `services/learning-service/seeds/` | ⏳ PENDIENTE — portar desde `curriculum_grade2.dart` | 🔓 INDEPENDIENTE |
| 3.10 | Seed: contenido Matemáticas 3° (15 lecciones) | `services/learning-service/seeds/` | ⏳ PENDIENTE — portar desde `curriculum_grade3.dart` | 🔓 INDEPENDIENTE |
| 3.11 | Tests unitarios learning | `services/learning-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 3.12 | Tests de integración learning | `services/learning-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 3.13 | Publicar evento `learning.lesson.submitted` | `services/learning-service/app/infrastructure/events.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 4 — Progress Service

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 4.1 | Spec dominio progress | `../../.sdd/implemented/features/domain-progress/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 4.2 | OpenAPI progress-service | `../../.sdd/implemented/features/domain-progress/progress-service.openapi.yaml` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 4.3 | Modelos de dominio progress | `services/progress-service/app/domain/models.py` | ✅ IMPLEMENTADO | 🔓 INDEPENDIENTE |
| 4.4 | Repositorios progress (LessonAttempt, UnitProgress, CourseProgress) | `services/progress-service/app/infrastructure/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 4.5 | Consumidor evento `learning.lesson.submitted` | `services/progress-service/app/infrastructure/consumers.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 4.6 | Use cases progress (get summary, get weekly, next lesson) | `services/progress-service/app/application/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 4.7 | Routers FastAPI progress | `services/progress-service/app/api/` | ⏳ PENDIENTE | ⛔ BLOQUEA A: `12.5-12.6` (frontend, dashboard parental con datos reales) |
| 4.8 | Migraciones Alembic progress (con particionado por mes) | `services/progress-service/alembic/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 4.9 | Tests unitarios progress | `services/progress-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 4.10 | Generación automática de reporte semanal (cron) | `services/progress-service/app/application/weekly_report.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 5 — Gamification Service

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 5.1 | Spec dominio gamification | `../../.sdd/implemented/features/domain-gamification/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 5.2 | OpenAPI gamification-service | `../../.sdd/implemented/features/domain-gamification/gamification-service.openapi.yaml` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 5.3 | Modelos de dominio gamification | `services/gamification-service/app/domain/models.py` | ✅ IMPLEMENTADO | 🔓 INDEPENDIENTE |
| 5.4 | Repositorios gamification (PlayerProfile, Achievement, CoinTransaction) | `services/gamification-service/app/infrastructure/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.5 | Consumidor evento `progress.lesson.completed` | `services/gamification-service/app/infrastructure/consumers.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.6 | Motor de XP y niveles | `services/gamification-service/app/domain/xp_engine.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.7 | Motor de streaks (con zona horaria Colombia UTC-5) | `services/gamification-service/app/domain/streak_engine.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.8 | Motor de logros (achievement evaluator) | `services/gamification-service/app/domain/achievement_engine.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.9 | Seed: catálogo inicial de 10 logros | `services/gamification-service/seeds/achievements.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.10 | Routers FastAPI gamification | `services/gamification-service/app/api/` | ⏳ PENDIENTE | ⛔ BLOQUEA A: `12.1-12.2` (frontend, pantallas de Logros/Ranking con datos reales) |
| 5.11 | Rankings en Redis (sorted sets, weekly) | `services/gamification-service/app/infrastructure/leaderboard_cache.py` | ⏳ PENDIENTE | ⛔ BLOQUEA A: `12.2` (frontend, Ranking) |
| 5.12 | Migraciones Alembic gamification | `services/gamification-service/alembic/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 5.13 | Tests unitarios gamification (XP, streaks, logros) | `services/gamification-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 6 — Notification Service

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 6.1 | Spec dominio notifications | `../../.sdd/implemented/features/domain-notifications/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 6.2 | Modelos de dominio notifications | `services/notification-service/app/domain/models.py` | ✅ IMPLEMENTADO | 🔓 INDEPENDIENTE |
| 6.3 | Consumidor eventos de gamificación (level up, streak) | `services/notification-service/app/infrastructure/consumers.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 6.4 | Consumidor evento `progress.weekly.generated` | `services/notification-service/app/infrastructure/consumers.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 6.5 | Integración FCM (push Android) | `services/notification-service/app/infrastructure/fcm.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE (requiere que el frontend registre el device token — coordinar antes de implementar) |
| 6.6 | Integración Resend/SendGrid (email) | `services/notification-service/app/infrastructure/email.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 6.7 | Templates de notificaciones (Jinja2) | `services/notification-service/app/templates/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 6.8 | Seed: templates iniciales (streak reminder, weekly report, level up) | `services/notification-service/seeds/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 6.9 | Tests unitarios notification | `services/notification-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 7 — Content Service

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 7.1 | Spec dominio content | `../../.sdd/implemented/features/domain-content/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 7.2 | OpenAPI content-service | `../../.sdd/implemented/features/domain-content/content-service.openapi.yaml` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 7.3 | Modelo de dominio content | `services/content-service/app/domain/models.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 7.4 | Integración S3 / Supabase Storage | `services/content-service/app/infrastructure/storage.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 7.5 | Generación de URLs firmadas | `services/content-service/app/application/signed_url.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 7.6 | Bundle manifest para offline (lista de assets por lección) | `services/content-service/app/application/bundle.py` | ⏳ PENDIENTE | ⛔ BLOQUEA A: `11.15` (frontend, cache offline con Drift) — sin manifest de assets no hay qué cachear |
| 7.7 | Routers FastAPI content | `services/content-service/app/api/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 7.8 | Tests unitarios content | `services/content-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 8 — Analytics Service

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 8.1 | Spec dominio analytics | `../../.sdd/implemented/features/domain-analytics/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 8.2 | OpenAPI analytics-service | `../../.sdd/implemented/features/domain-analytics/analytics-service.openapi.yaml` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 8.3 | Consumidor de todos los eventos de dominio | `services/analytics-service/app/infrastructure/consumers.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 8.4 | Persistencia de eventos (append-only, particionado) | `services/analytics-service/app/infrastructure/repository.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 8.5 | API de resumen para dashboard parental | `services/analytics-service/app/api/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 8.6 | Tests unitarios analytics | `services/analytics-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## BLOQUE 9 — Parent Service

| # | Spec / Tarea | Archivo | Estado | Dependencia |
|---|-------------|---------|--------|--------------|
| 9.1 | Spec dominio parents | `../../.sdd/implemented/features/domain-parents/technical-specs.md` | 📋 SPEC LISTA | 🔓 INDEPENDIENTE |
| 9.2 | OpenAPI parent-service | `../../.sdd/implemented/features/domain-parents/parent-service.openapi.yaml` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 9.3 | Modelo controles parentales | `services/parent-service/app/domain/models.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 9.4 | Dashboard parental (agrega progress + gamification) | `services/parent-service/app/application/dashboard.py` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 9.5 | Controles parentales (límites, horarios, bloqueo) | `services/parent-service/app/application/controls.py` | ⏳ PENDIENTE | ⛔ BLOQUEA A: `12.7` (frontend, pantalla de configuración/controles parentales con datos reales) |
| 9.6 | Routers FastAPI parent | `services/parent-service/app/api/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |
| 9.7 | Tests unitarios parent | `services/parent-service/tests/` | ⏳ PENDIENTE | 🔓 INDEPENDIENTE |

---

## ⚡ PRIORIDAD ACTUAL — vertical slice de auth-service

Ver justificación completa en `../../.sdd/implemented/decisions/ADR-006-vertical-slice-backend.md` (estado `proposed`, pendiente de tu aprobación en `../../.sdd/SPEC_BACKLOG.md`, decisión P2).

| # | Tarea | Depende de | Dependencia cross-repo |
|---|-------|-----------|--------------------------|
| B1 | Arreglar `app/main.py`: crear `app/api/auth.py` y `app/api/children.py` (o ajustar el import) para que el servicio arranque sin `ImportError` | — | 🔓 INDEPENDIENTE |
| B2 | Implementar use cases: registro padre, login padre, login niño (PIN), refresh token (`app/application/`) | B1 | 🔓 INDEPENDIENTE |
| B3 | Repositorios SQLAlchemy + migración Alembic inicial (`accounts`, `child_profiles`) usando `../../.sdd/implemented/features/database-schema/technical-specs.md` | B2 | 🔓 INDEPENDIENTE |
| B4 | Tests unitarios (use cases) + integración (endpoints) en `services/auth-service/tests/` | B3 | 🔓 INDEPENDIENTE |
| B5 | Verificar boot real vía `docker-compose up auth-service` + smoke test manual, **actualizar `backend-status.md` a 🟢 para auth-service** | B4 | ⛔ BLOQUEA A: `F1` (frontend, conectar `ApiClient` real) |

*Siguiente ítem a iniciar: **B1**.*

---

## Resumen de progreso (backend)

| Bloque | Total | Spec Lista | En Curso | Implementado |
|--------|-------|-----------|---------|-------------|
| 1. Infraestructura (backend) | 6 | 4 | 0 | 2 |
| 2. Auth Service | 10 | 2 | 0 | 1 |
| 3. Learning Service | 13 | 2 | 0 | 1 |
| 4. Progress Service | 10 | 2 | 0 | 1 |
| 5. Gamification Service | 13 | 2 | 0 | 1 |
| 6. Notification Service | 9 | 1 | 0 | 1 |
| 7. Content Service | 8 | 1 | 0 | 0 |
| 8. Analytics Service | 6 | 1 | 0 | 0 |
| 9. Parent Service | 7 | 1 | 0 | 0 |
| **TOTAL BACKEND** | **82** | **16** | **0** | **7** |

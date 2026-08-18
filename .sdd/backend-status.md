---
spec-version: 1.0.0
type: integration-status
status: draft
owner: equipo-backend
last-updated: 2026-08-17
consumed-by: eduplay-ft (frontend)
related-specs:
  - ../../.sdd/implemented/features/domain-auth/auth-service.openapi.yaml
  - ../../.sdd/implemented/features/database-schema/technical-specs.md
  - ../../.sdd/implemented/decisions/ADR-006-vertical-slice-backend.md
  - SPEC_BACKLOG.md
---

# Backend — Estado real para el Frontend

> **Lo mantiene el backend.** El frontend lo lee para saber qué puede integrar hoy sin arriesgarse a romper. Mientras un servicio no diga 🟢 **DISPONIBLE** aquí, el frontend debe seguir usando su mock correspondiente — no intentar conectar contra un servicio en 🔴 o 🟡.
>
> Actualizar este archivo es parte de terminar una tarea del backend que cambie el estado de un servicio (ver `../SPEC_BACKLOG.md`), no un paso opcional posterior.

## Leyenda

- 🔴 **NO DISPONIBLE** — no arranca o no existe código más allá de modelos
- 🟡 **EN DESARROLLO** — arranca, pero el contrato aún puede cambiar; no integrar todavía
- 🟢 **DISPONIBLE** — contrato estable, probado, seguro integrar

## Estado por servicio

| Servicio | Estado | Base URL (dev, planeada) | Bloquea a (frontend) |
|---|---|---|---|
| auth-service | 🔴 NO DISPONIBLE — `app/main.py` tiene un `ImportError`, el proceso no levanta | `http://localhost:8001/v1` | `10.7`, `F1` |
| learning-service | 🔴 NO DISPONIBLE — solo `domain/models.py` | `http://localhost:8002/v1` | `11.8` |
| progress-service | 🔴 NO DISPONIBLE — solo `domain/models.py` | `http://localhost:8003/v1` | `12.5`, `12.6` (datos reales) |
| gamification-service | 🔴 NO DISPONIBLE — solo `domain/models.py` | `http://localhost:8004/v1` | `12.1`, `12.2` (datos reales) |
| notification-service | 🔴 NO DISPONIBLE — solo `domain/models.py` | — | — |
| content-service | 🔴 NO DISPONIBLE — carpetas vacías, sin `models.py` | — | `11.15`, `13.6` |
| analytics-service | 🔴 NO DISPONIBLE — carpetas vacías | — | — |
| parent-service | 🔴 NO DISPONIBLE — carpetas vacías | — | `12.7` (datos reales) |

**Ninguno de los 8 servicios está integrable hoy.** El primero en pasar a 🟢 será `auth-service`, vía el vertical slice descrito en `SPEC_BACKLOG.md` (tareas B1-B5).

## Contrato de auth-service (PLANEADO — spec, aún no implementado)

Fuente: `../../.sdd/implemented/features/domain-auth/auth-service.openapi.yaml`. Cuando `auth-service` pase a 🟢, esta sección se reemplaza por el contrato **real y verificado** (con ejemplos de request/response probados contra el servicio corriendo).

| Endpoint | Método | Request | Response 200/201 |
|---|---|---|---|
| `/auth/register` | POST | `{email, password, consent_given: true}` | `{account_id, email, message}` |
| `/auth/login` | POST | `{email, password}` | `AuthTokensResponse` |
| `/auth/child/login` | POST | `{child_id, pin: "^\\d{4}$"}` | `AuthTokensResponse` |
| `/auth/refresh` | POST | `{refresh_token}` | `AuthTokensResponse` |
| `/auth/logout` | POST (bearer) | — | 204 |
| `/auth/children` | POST (bearer) | `{display_name, grade: 1-5, avatar_id, pin}` | `ChildProfileResponse` |
| `/auth/children` | GET (bearer) | — | `ChildProfileResponse[]` |

```
AuthTokensResponse = {
  access_token: string (JWT, 1h),
  refresh_token: string (30 días),
  token_type: "bearer",
  actor_type: "parent" | "child",
  actor_id: string (uuid)
}

ChildProfileResponse = {
  child_id: string (uuid),
  display_name: string,
  grade: int (1-5),
  avatar_url: string (uri),
  created_at: string (date-time)
}
```

### ✅ Discrepancia cerrada del lado frontend (2026-08-17)

`AuthRepository.register()` en el frontend ya exige `consentGiven: bool` (antes no lo tenía) y la nueva pantalla `ParentRegisterScreen` obliga a marcar el consentimiento parental antes de enviar — ver `../eduplay-ft/.sdd/frontend-status.md`. **Sigue pendiente del lado backend**: cuando se implementen `2.5`/`2.6`, el router debe esperar `consent_given` (snake_case) en el body — el frontend envía `consentGiven` en Dart y deberá serializarlo como `consent_given` en el datasource remoto (`10.7`), no asumir que el nombre calza igual.

Las entidades `AuthTokens` y `ChildProfile` del frontend (`auth_entities.dart`) sí calzan 1:1 con `AuthTokensResponse`/`ChildProfileResponse` — bajo riesgo de reshape ahí.

## Próxima actualización esperada

Cuando `B5` (`SPEC_BACKLOG.md`) se complete: cambiar `auth-service` a 🟢, poner la URL real de desarrollo, y reemplazar la tabla "PLANEADO" de arriba por el contrato verificado contra el servicio corriendo (incluir un ejemplo real de cada request/response, no solo el schema).

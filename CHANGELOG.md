# Changelog

Todos los cambios relevantes de este repositorio se documentan siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [1.1.0] - 2026-12-04

### Agregado
- **Regla de Cambios Quirúrgicos y sesiones seguras (`claude-global/CLAUDE.md`):** Restringe ediciones estrictamente a la tarea solicitada, protege tests existentes y prohíbe roles/permisos en `localStorage` o autenticación casera.
- **AppSec avanzado (`/auditoria-seguridad`):** Revocación de sesiones al cambiar contraseña, expiración explícita, límite por IP en login, anti-enumeración, limpieza de metadatos EXIF/GPS, buckets privados con Presigned URLs, filtro `deleted_at IS NULL`, bloqueo de `CORS: *` y aislamiento de contexto IA.
- **UX/UI anti-cliché (`/auditoria-ui`) y escalabilidad (`/auditoria-rendimiento`):** Reglas contra estética genérica de IA, objetivo táctil mínimo `44x44px`, prevención FOUT/CLS, no *preloaders* artificiales y validación de subidas directas vía Presigned URLs (R2/S3).
- **Pre-lanzamiento integral (`/pre-lanzamiento` + `guias/06`):** DNS de correo (**SPF, DKIM, DMARC**), anti-spam (Turnstile/*honeypot*), bloqueo real de cookies previo al consentimiento, cumplimiento Ley 1581 (casilla sin pre-marcar + log + licencias), límites de hosting comercial y checklist App Store / Google Play.
- **Operación y ahorro de tokens (`plantillas/PLAN.md` + `guias/05`):** Estrategia oficial `/advisor opus` (Sonnet + Opus asesor + Haiku), tabla de *Agent Steering* (*Always Steer Forward*) y recorte/compresión de *screenshots*.

## [1.0.0] - 2026-12-04

### Agregado
- **Respaldo limpio de configuración global (`claude-global/`):** `CLAUDE.md` compacto de ingeniería, escudo de permisos `settings.json` (bloqueo de lectura de `.env` y comandos destructivos) y 4 skills de auditoría bajo demanda (`/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento`, `/pre-lanzamiento`) con `disable-model-invocation: true`.
- **7 guías operativas paso a paso (`guias/00` a `06`):** Desde la preparación del entorno local en Windows ($0) hasta el checklist de producción y disciplina de tokens para Claude Pro.
- **5 plantillas listas para copiar (`plantillas/`):** `CLAUDE.md`, `SPEC.md`, `PLAN.md`, `.mcp.json` y `ci.yml`.
- **Entorno de pruebas automatizado (`scripts/test-kit.py` + `.github/workflows/ci.yml`):** Valida UTF-8 sin BOM, JSON válido, reglas `permissions.deny`, protección de tokens en skills y ausencia de secretos/credenciales antes de integrar `dev` en `main`.
- **Presentación profesional del repositorio:** `README.md` con badges, diagrama Mermaid de flujo e integración con `software-discovery-kit`, `LICENSE` MIT, `CHANGELOG.md` y `CONTRIBUTING.md`.
# Changelog

Todos los cambios relevantes de este repositorio se documentan siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-04

### Agregado
- **Respaldo limpio de configuración global (`claude-global/`):** `CLAUDE.md` compacto de ingeniería, escudo de permisos `settings.json` (bloqueo de lectura de `.env` y comandos destructivos) y 4 skills de auditoría bajo demanda (`/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento`, `/pre-lanzamiento`) con `disable-model-invocation: true`.
- **7 guías operativas paso a paso (`guias/00` a `06`):** Desde la preparación del entorno local en Windows ($0) hasta el checklist de producción y disciplina de tokens para Claude Pro.
- **5 plantillas listas para copiar (`plantillas/`):** `CLAUDE.md`, `SPEC.md`, `PLAN.md`, `.mcp.json` y `ci.yml`.
- **Entorno de pruebas automatizado (`scripts/test-kit.py` + `.github/workflows/ci.yml`):** Valida UTF-8 sin BOM, JSON válido, reglas `permissions.deny`, protección de tokens en skills y ausencia de secretos/credenciales antes de integrar `dev` en `main`.
- **Presentación profesional del repositorio:** `README.md` con badges, diagrama Mermaid de flujo e integración con `software-discovery-kit`, `LICENSE` MIT, `CHANGELOG.md` y `CONTRIBUTING.md`.
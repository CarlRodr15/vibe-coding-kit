# Vibe Coding Kit — Entorno Profesional de Desarrollo con Claude Code

Repositorio guía y respaldo operativo para programar aplicaciones web, APIs, scripts y software en Windows con **Claude Code (Plan Pro)** aplicando seguridad, rendimiento, accesibilidad y control de consumo de tokens.

Se conecta directamente con el paquete `handoff/` generado por el repositorio hermano **software-discovery-kit**.

## Estructura del repositorio

    vibe-coding-kit/
    |-- README.md
    |-- .gitignore
    |-- claude-global/                 # Respaldo limpio para restaurar en $HOME\.claude\
    |   |-- CLAUDE.md                  # Reglas globales de ingeniería (~80 líneas)
    |   |-- settings.json              # Escudo de permisos (bloqueo de .env y comandos destructivos)
    |   +-- skills/                    # 4 skills bajo demanda (disable-model-invocation: true)
    |       |-- auditoria-seguridad/SKILL.md
    |       |-- auditoria-ui/SKILL.md
    |       |-- auditoria-rendimiento/SKILL.md
    |       +-- pre-lanzamiento/SKILL.md
    |-- guias/                         # Ruta paso a paso (Fases 0 a 6)
    |   |-- 00-setup-entorno-local.md
    |   |-- 01-claude-global-y-seguridad.md
    |   |-- 02-skills-propios.md
    |   |-- 03-plantillas-proyectos.md
    |   |-- 04-preparacion-proyectos-reales.md
    |   |-- 05-manual-operativo-diario.md
    |   +-- 06-checklist-produccion.md
    +-- plantillas/                    # Base para copiar a cada proyecto nuevo
        |-- CLAUDE.md
        |-- SPEC.md
        |-- PLAN.md
        |-- .mcp.json
        +-- ci.yml

## Restauración rápida en un PC nuevo (Windows)

Después de completar la guía `00-setup-entorno-local.md`, puedes restaurar toda la configuración global de Claude en 3 líneas de PowerShell:

    New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null
    Copy-Item ".\claude-global\CLAUDE.md", ".\claude-global\settings.json" "$HOME\.claude\" -Force
    Copy-Item ".\claude-global\skills\*" "$HOME\.claude\skills\" -Recurse -Force

## Flujo completo (de idea a producción)

1. **Pre-Programación (`software-discovery-kit`):** Entrevista, requisitos SRS, arquitectura, UX y generación de `handoff/`.
2. **Preparación ($0):** Crear repo en `$HOME\proyectos\<slug>` y copiar los archivos de `handoff/` más `plantillas/ci.yml`.
3. **Construcción (Claude Pro):** Cortes verticales con Sonnet, `/clear` entre cortes, `git commit` por avance y auditorías bajo demanda (`/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento`, `/pre-lanzamiento`).
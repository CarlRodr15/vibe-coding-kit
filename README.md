<div align="center">

# Vibe Coding Kit

### Fábrica Profesional de Desarrollo de Software con Claude Code (Windows)

Entorno completo de ingeniería asistida por IA con reglas globales compactas, **escudo de permisos (`settings.json`)**, **4 skills de auditoría bajo demanda**, plantillas listas para producción y disciplina de consumo de tokens para **Claude Pro**.

[![CI Validación](https://github.com/CarlRodr15/vibe-coding-kit/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/CarlRodr15/vibe-coding-kit/actions/workflows/ci.yml)
[![Versión](https://img.shields.io/badge/versi%C3%B3n-1.0.0-0F172A?style=flat-square)](https://github.com/CarlRodr15/vibe-coding-kit/releases)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-0F766E?style=flat-square)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Pro_Optimized-D97706?style=flat-square)](claude-global)
[![Seguridad](https://img.shields.io/badge/AppSec-OWASP_%7C_RBAC_%7C_RLS_%7C_Ley_1581-1D4ED8?style=flat-square)](claude-global/skills/auditoria-seguridad/SKILL.md)
[![Accesibilidad](https://img.shields.io/badge/A11y-WCAG_2.1_AA_%7C_NTC_5854-475569?style=flat-square)](claude-global/skills/auditoria-ui/SKILL.md)

[Arquitectura del Flujo](#-arquitectura-del-flujo-completo) •
[Skills de Auditoría](#-skills-globales-de-auditoría-4) •
[Restauración Rápida](#-restauración-rápida-en-windows) •
[Pruebas y CI](#-entorno-de-pruebas-y-flujo-de-ramas) •
[Autor](#-autor)

</div>

---

## ¿Qué problema resuelve?

Programar con IA sin ingeniería previa ni controles suele producir código vulnerable (IDOR, *Mass Assignment*, secretos en frontend), interfaces genéricas sin estados de borde y agotamiento rápido de la cuota mensual.

**Vibe Coding Kit** estandariza el entorno de desarrollo para que Claude Code trabaje como un equipo senior disciplinado:

- **Escudo de seguridad activo:** bloquea la lectura de `.env`, llaves privadas y comandos destructivos desde `settings.json`.
- **Economía estricta de tokens:** `CLAUDE.md` compacto y 4 skills de auditoría con `disable-model-invocation: true` (cero consumo hasta invocarlos).
- **Cortes verticales + CI:** cada funcionalidad se entrega de extremo a extremo (`BD -> API -> UI -> Prueba`), con `git commit` y `/clear`.

---

## Arquitectura del Flujo Completo

Este repositorio funciona como la **Fábrica de Código** conectada al paquete `handoff/` que produce el estudio hermano [**`software-discovery-kit`**](https://github.com/CarlRodr15/software-discovery-kit):

```mermaid
flowchart LR
    DISC["software-discovery-kit<br/>(Estudio Pre-Código + Word)"] -->|handoff/: CLAUDE.md, SPEC.md,<br/>PLAN.md, .env.example| PREP["Fase 4: Preparación ($0)<br/>Repo + rama dev + ci.yml"]
    PREP --> BUILD["Fase 5: Cortes Verticales<br/>(Sonnet + /clear + git commit)"]
    BUILD --> AUD["Auditorías bajo demanda<br/>Seguridad · UI · Rendimiento"]
    AUD --> PRE["/pre-lanzamiento<br/>Checklist Producción"]
    PRE --> PROD["Despliegue + Monitoreo<br/>(/api/health)"]
```

---

## Skills Globales de Auditoría (4)

Ubicados en `claude-global/skills/` (se restauran en `$HOME\.claude\skills\`):

| Comando | Enfoque de auditoría | Qué verifica |
| :--- | :--- | :--- |
| `/auditoria-seguridad` | AppSec / OWASP | RBAC, Anti-IDOR, Zod (anti-*Mass Assignment*), RLS, *rate-limiting*, secretos y Ley 1581 |
| `/auditoria-ui` | UX/UI y A11y | 4 estados obligatorios (carga, vacío, error, éxito), responsive (`375px`/`768px`/`1280px+`) y WCAG 2.1 AA / NTC 5854 |
| `/auditoria-rendimiento` | Escalabilidad | Paginación, índices en BD, consultas N+1, peso de bundle e imágenes optimizadas |
| `/pre-lanzamiento` | Salida a producción | Variables de entorno, `/api/health`, CORS, backups, página `404`, `favicon` y CI en verde |

---

## Guía Paso a Paso (Fases 0 a 6)

| Guía | Contenido |
| :--- | :--- |
| [`00-setup-entorno-local.md`](guias/00-setup-entorno-local.md) | Instalación en Windows (Git, Node LTS, Python, `gh`, VS Code, `markitdown`) |
| [`01-claude-global-y-seguridad.md`](guias/01-claude-global-y-seguridad.md) | Reglas globales `CLAUDE.md` y escudo de permisos `settings.json` |
| [`02-skills-propios.md`](guias/02-skills-propios.md) | Creación y verificación de los 4 skills de auditoría bajo demanda |
| [`03-plantillas-proyectos.md`](guias/03-plantillas-proyectos.md) | Plantillas base (`CLAUDE.md`, `SPEC.md`, `PLAN.md`, `.mcp.json`, `ci.yml`) |
| [`04-preparacion-proyectos-reales.md`](guias/04-preparacion-proyectos-reales.md) | Inicialización de repositorios reales en `$HOME\proyectos\` ($0 antes de Pro) |
| [`05-manual-operativo-diario.md`](guias/05-manual-operativo-diario.md) | Rutina diaria en Claude Pro: cortes verticales, `/clear`, commits y pruebas |
| [`06-checklist-produccion.md`](guias/06-checklist-produccion.md) | Validación final, despliegue, dominio y mantenimiento |

---

## Restauración Rápida en Windows

En un PC nuevo o recién formateado (después de completar `guias/00-setup-entorno-local.md`), clona el kit y restaura toda la configuración global de Claude en 3 líneas de PowerShell:

```powershell
git clone [https://github.com/CarlRodr15/vibe-coding-kit.git](https://github.com/CarlRodr15/vibe-coding-kit.git) "$HOME\vibe-coding-kit"
New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null
Copy-Item "$HOME\vibe-coding-kit\claude-global\CLAUDE.md", "$HOME\vibe-coding-kit\claude-global\settings.json" "$HOME\.claude\" -Force
Copy-Item "$HOME\vibe-coding-kit\claude-global\skills\*" "$HOME\.claude\skills\" -Recurse -Force
```

---

## Entorno de Pruebas y Flujo de Ramas

Ningún cambio llega directo a `main` sin validación automatizada:

- **Rama `dev`:** Entorno de pruebas para nuevas reglas, skills o plantillas.
- **Suite local (`python scripts/test-kit.py`):** Valida UTF-8 sin BOM, sintaxis JSON, reglas `permissions.deny`, `disable-model-invocation: true` en los 4 skills y ausencia de secretos o credenciales rastreadas por Git.
- **GitHub Actions CI (`.github/workflows/ci.yml`):** Se ejecuta en cada `push` a `dev`/`main` y en cada **Pull Request** hacia `main`.

---

## Estructura del Repositorio

```text
vibe-coding-kit/
├── README.md
├── LICENSE                                  # Licencia MIT
├── CHANGELOG.md                             # Historial de versiones
├── CONTRIBUTING.md                          # Lineamientos y flujo dev -> main
├── .gitignore                               # Protección contra .env y llaves privadas
├── .github/workflows/ci.yml                 # Validación automática en GitHub Actions
├── scripts/
│   └── test-kit.py                          # Suite automatizada de integridad y seguridad
├── claude-global/                           # Respaldo limpio para restaurar en $HOME\.claude\
│   ├── CLAUDE.md
│   ├── settings.json
│   └── skills/                              # 4 skills de auditoría bajo demanda
├── guias/                                   # Ruta completa Fases 0 a 6
└── plantillas/                              # Base para copiar a cada proyecto nuevo
    ├── CLAUDE.md
    ├── SPEC.md
    ├── PLAN.md
    ├── .mcp.json
    └── ci.yml
```

---

## Ecosistema Completo

| Repositorio | Rol | Propósito |
| :--- | :--- | :--- |
| [**`software-discovery-kit`**](https://github.com/CarlRodr15/software-discovery-kit) | Estudio Pre-Código | Levantamiento, SRS, arquitectura, UX, entregables Word editables y `handoff/` |
| **`vibe-coding-kit`** *(este repo)* | Fábrica de Código | Desarrollo en cortes verticales, escudo de permisos, CI y auditorías |

---

## Autor

**Carlos Andrés Rodríguez Benjumea**  
Especialista en TIC, Gobierno Digital y Desarrollo de Software  
📍 Calima El Darién, Valle del Cauca, Colombia  

[![GitHub](https://img.shields.io/badge/GitHub-@CarlRodr15-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/CarlRodr15)

---

<div align="center">
Distribuido bajo licencia <strong>MIT</strong>. Si este kit te resulta útil, deja una ⭐ en el repositorio.
</div>
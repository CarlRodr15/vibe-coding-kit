# Fase 3: Plantillas Reutilizables por Tipo de Proyecto

Guarda estas plantillas dentro de `$HOME\vibe-coding-kit\plantillas\` para copiarlas en segundos cada vez que inicies un proyecto nuevo (Spec-Driven Development).

## 3.1. Matriz de decisión de arquitectura

Antes de escribir una sola línea de código, elige el stack mínimo necesario para el problema:

| Tipo de proyecto | Stack recomendado | Despliegue sugerido | Notas clave |
| :--- | :--- | :--- | :--- |
| **Landing / Web institucional estática** | HTML/CSS/JS o React + Vite (estático) | Vercel / Cloudflare Pages | Priorizar velocidad, WebP, SEO, `sitemap.xml` y formulario con antispam. |
| **App Web Full-Stack / Panel / Directorio** | React + Vite + TypeScript / Node.js + Express + Prisma + PostgreSQL | Frontend en Vercel; API en Render o VPS Linux; BD en Supabase o PostgreSQL propio | Separar `routes -> controllers -> services -> repositories`. Activar RLS en Supabase. |
| **App Móvil (sin necesidad de tiendas)** | **PWA** sobre tu app React/Vite | Mismo hosting web (HTTPS) | Costo $0, soporte offline, sin revisión de Apple/Google. |
| **App Móvil (empaquetar web existente)** | **CapacitorJS** sobre React/Vite | Play Store ($25 único) / App Store ($99/año) | Compilar iOS requiere Mac o CI en la nube (Codemagic/GitHub Actions). |
| **App Móvil nativa dedicada** | **React Native (Expo)** *(o Flutter si la prioridad es UI idéntica pixel-perfect)* | Play Store / App Store | React Native aprovecha tu experiencia en JS/TS/React. |
| **Script / Automatización / Kiosco / Servidor** | PowerShell, Bash o Python / Node.js en Linux (Ubuntu Server / Xubuntu) | Local, Proxmox, mini PC o servidor SSH | Documentar dependencias, permisos de sistema y servicio `systemd` si corre continuo. |

---

## 3.2. Plantilla de `CLAUDE.md` de proyecto

Copiar en la raíz de cada repositorio nuevo y rellenar los corchetes `[...]`:

```markdown
# Contexto del Proyecto: [NOMBRE DEL PROYECTO]

## Descripción breve
[Qué hace el sistema en 2-3 líneas y quiénes son sus usuarios].

## Stack técnico
- **Frontend:** [ej. React + Vite + TypeScript + Tailwind CSS]
- **Backend:** [ej. Node.js + Express + TypeScript + Zod]
- **Base de datos:** [ej. PostgreSQL (Supabase) + Prisma ORM]
- **Despliegue:** [ej. Vercel (web) / Render o VPS Linux (API)]

## Comandos principales
- Instalar: `npm install`
- Desarrollo: `npm run dev`
- Compilar (build): `npm run build`
- Lint / Typecheck: `npm run lint` / `npx tsc --noEmit`
- Pruebas: `npm test`
- Migraciones BD: `npx prisma migrate dev` / `npx prisma generate`

## Estructura de carpetas y arquitectura
- `src/routes/` -> Definición de endpoints y middlewares (auth, rate-limit).
- `src/controllers/` -> Validación de entrada (`zod`) y respuestas HTTP.
- `src/services/` -> Lógica de negocio pura.
- `src/repositories/` -> Consultas a Prisma/BD (paginadas, sin N+1).
- `src/middlewares/` -> Auth, manejo global de errores, CORS.

## Reglas específicas de este repositorio
- Documento de especificación vigente: leer `SPEC.md` y `PLAN.md` antes de crear módulos nuevos.
- [Agregar aquí restricciones propias: paleta institucional, modo offline, compatibilidad Safari iOS, hardware específico, etc.].
- Nunca tocar archivos fuera del módulo en curso sin preguntar.
```

---

## 3.3. Plantilla de `SPEC.md` (Especificación) y `PLAN.md` (Cortes Verticales)

### `SPEC.md`

```markdown
# Especificación Funcional y Técnica — [NOMBRE DEL PROYECTO]

## 1. Objetivo y alcance
- **Problema que resuelve:** [Descripción concreta]
- **Dentro del alcance (MVP):**
  - [Funcionalidad 1]
  - [Funcionalidad 2]
- **Fuera del alcance (NO construir ahora):**
  - [Ej. Pasarela de pagos, chat en vivo, app nativa]

## 2. Roles y matriz de permisos
| Rol | Qué puede ver | Qué puede crear/editar | Qué puede eliminar |
| :--- | :--- | :--- | :--- |
| Público / Invitado | [ej. Catálogo público] | Nada | Nada |
| Usuario autenticado | Solo sus propios registros | Solo sus propios registros | Solo sus propios registros |
| Administrador | Todos los registros | Todos los registros | Con confirmación y log |

## 3. Modelo de datos (Entidades, Índices y RLS)
- **Entidad 1 (`User`):** `id (uuid)`, `email (unique)`, `passwordHash`, `role`, `createdAt`.
  - *Índices:* `email`
  - *RLS:* Activo (solo lectura/edición propia o vía backend).
- **Entidad 2 (`[Nombre]`):** `id (uuid)`, `userId (FK)`, `[campos...]`, `createdAt`.
  - *Índices:* `userId`, `[columna de filtro/orden frecuente]`
  - *RLS:* Activo.

## 4. Endpoints principales (API)
| Método | Ruta | Auth / Rol | Propósito |
| :--- | :--- | :--- | :--- |
| GET | `/api/health` | Público | Estado de servidor y BD |
| POST | `/api/auth/login` | Público (rate-limited) | Inicio de sesión |
| GET | `/api/[recurso]` | Autenticado | Listado paginado |
| POST | `/api/[recurso]` | Autenticado | Crear registro validado |

## 5. Pantallas y flujos críticos
1. **[Pantalla 1]:** [Qué muestra, estados vacío/carga/error y acción principal].
2. **[Pantalla 2]:** [Qué muestra y flujo de usuario].

## 6. Requisitos no funcionales
- **Tipo de visibilidad:** [Pública con SEO / Privada sin indexación]
- **Datos personales:** [Sí — aplicar Ley 1581 de 2012 / No]
- **Dispositivos prioritarios:** [Móvil Safari/Chrome, escritorio, pantalla táctil, etc.]
```

### `PLAN.md`

```markdown
# Plan de Construcción por Cortes Verticales — [NOMBRE DEL PROYECTO]

> Regla: Completar un corte, probarlo, hacer `git commit` y ejecutar `/clear` antes de pasar al siguiente.

- [ ] **Corte 0 — Base:** Estructura de carpetas, configuración TypeScript/lint, `.env.example`, `/api/health` y GitHub Actions CI.
- [ ] **Corte 1 — Datos y Auth:** Esquema Prisma + índices + RLS + seeds ficticios + registro/login seguro con rate limit y tests de integración.
- [ ] **Corte 2 — Módulo principal [Nombre]:** Migración -> Endpoints CRUD paginados con anti-IDOR -> Pantallas frontend con skeletons y estados -> Prueba crítica.
- [ ] **Corte 3 — Módulo secundario [Nombre]:** [Repetir flujo vertical].
- [ ] **Corte 4 — Auditorías:** Ejecutar `/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento` y `/pre-lanzamiento`.
```

---

## 3.4. Plantilla `.mcp.json` minimalista (Opcional, bajo demanda)

Solo añade este archivo en la raíz del proyecto **cuando realmente necesites** documentación al día de librerías (**Context7**) o pruebas visuales automatizadas en navegador (**Playwright**). Mantén los MCP desactivados en proyectos simples para ahorrar tokens.

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    },
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

---

## 3.5. Plantilla de GitHub Actions CI (`.github/workflows/ci.yml`)

Evita que código roto por una edición de IA llegue a producción. Es **gratuita** para repositorios públicos y tiene 2.000 minutos/mes gratis en repositorios privados.

```yaml
name: CI — Verificación Automática

on:
  push:
    branches: [main, dev]
  pull_request:
    branches: [main, dev]

jobs:
  verificar:
    runs-on: ubuntu-latest

    steps:
      - name: Descargar repositorio
        uses: actions/checkout@v4

      - name: Configurar Node.js
        uses: actions/setup-node@v4
        with:
          node-version: "20"
          cache: "npm"

      - name: Instalar dependencias
        run: npm ci

      - name: Verificar tipos y lint
        run: |
          npm run lint --if-present
          npx tsc --noEmit || true

      - name: Compilar proyecto (Build)
        run: npm run build --if-present

      - name: Ejecutar pruebas críticas
        run: npm test --if-present
```

> Nota: Si tu proyecto separa carpetas `frontend/` y `backend/`, duplica los pasos usando `working-directory: ./frontend` y `working-directory: ./backend`, y quita el `|| true` de `tsc --noEmit` en cuanto tengas TypeScript configurado para que cualquier error de tipo bloquee el merge.
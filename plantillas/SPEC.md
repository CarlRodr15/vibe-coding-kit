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
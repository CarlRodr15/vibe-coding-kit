---
name: auditoria-seguridad
description: Audita el repositorio contra las vulnerabilidades críticas más comunes en desarrollo web y apps asistidas por IA (OWASP Top 10, IDOR, RLS, Mass Assignment, Auth y secretos).
disable-model-invocation: true
---

Actúa como auditor senior de seguridad de aplicaciones (AppSec). Revisa el proyecto actual sin modificar archivos todavía y entrega un informe priorizado.

## Checklist obligatorio a revisar

1. **Secretos y entorno**
   - Buscar API keys, tokens, contraseñas o cadenas de conexión hardcodeadas en el código.
   - Verificar que no existan secretos con prefijos públicos de frontend (`VITE_`, `NEXT_PUBLIC_`).
   - Confirmar que `.env*` esté en `.gitignore` y que exista `.env.example` sin valores reales.
2. **Autorización y Anti-IDOR**
   - Revisar cada ruta protegida en el backend: debe validar autenticación, rol y **propiedad del recurso** antes de leer, editar o borrar.
   - Detectar permisos validados únicamente ocultando elementos en el frontend.
3. **Validación de entrada y Mass Assignment**
   - Detectar cualquier uso directo de `req.body` pasado a `create()` o `update()` sin esquema de validación explícito (ej. `zod`).
   - Verificar que no haya concatenación de SQL ni `$queryRawUnsafe`.
4. **Base de datos y Supabase**
   - Revisar `schema.prisma` o migraciones SQL: confirmar que existan políticas **RLS (Row Level Security)** activas en todas las tablas expuestas.
   - Verificar uso de IDs no secuenciales (`uuid`/`cuid`) en recursos públicos.
5. **Autenticación y sesiones**
   - Confirmar hash seguro de contraseñas (`bcrypt`/`argon2`).
   - Verificar mensajes genéricos en errores de login (sin revelar si el correo existe).
   - Revisar dónde se guarda el token en frontend (alertar si hay JWT sensibles en `localStorage` en lugar de cookies `HttpOnly`, `Secure`, `SameSite`).
6. **Rate Limiting, CORS, Errores y Webhooks**
   - Confirmar límite de peticiones en `/login`, `/register`, recuperación de contraseña y endpoints que llamen a APIs externas o de IA.
   - Alertar si existe `cors({ origin: '*' })` o configuración permisiva en producción.
   - Verificar que el manejador global de errores no devuelva *stack traces* ni errores internos de BD en producción.
   - Confirmar verificación de firma criptográfica (HMAC) en webhooks externos.
7. **XSS, Archivos, Debug y Dependencias**
   - Buscar usos de `dangerouslySetInnerHTML`, `innerHTML` o renderizado de HTML sin sanear.
   - Si hay subida de archivos: verificar validación de extensión, tamaño máximo, tipo MIME real y renombrado en servidor.
   - Detectar rutas de prueba/debug/admin sin protección.
   - Ejecutar o sugerir `npm audit --omit=dev` para dependencias con vulnerabilidades críticas/altas.

## Formato de salida obligatorio

Entrega primero una tabla resumen:

| Severidad | Archivo y línea | Vulnerabilidad | Solución concreta |
| :--- | :--- | :--- | :--- |

Clasifica en **CRÍTICO**, **ALTO**, **MEDIO** o **BAJO**. Al final pregunta si deseas que corrija primero los hallazgos CRÍTICOS y ALTOS uno por uno.

## Controles AppSec Avanzados (v1.1)
Verifica adicionalmente estos vectores críticos:
- **Almacenamiento cliente:** Cero roles, permisos o banderas de acceso confiando en `localStorage`/`sessionStorage`.
- **Sesiones y contraseñas:** Expiración explícita de sesiones/tokens, **revocación de sesiones activas al cambiar contraseña**, límite de intentos por IP en login/recuperación y mensajes genéricos **anti-enumeración** (no confirmar si un correo existe).
- **Archivos y almacenamiento:** Buckets privados sin acceso público directo, subida mediante **Presigned URLs** (expiración corta) validando MIME/tamaño en servidor, y eliminación de **metadatos EXIF/GPS** en imágenes subidas por usuarios.
- **Base de datos y API:** Filtro obligatorio `deleted_at IS NULL` en entidades con *soft-delete* (incluyendo políticas RLS), prohibido `Access-Control-Allow-Origin: *` en APIs con credenciales, y cero *stack traces* o errores internos expuestos al cliente.
- **Funciones con IA (si aplica):** Aislamiento estricto de contexto por `user_id`/`tenant_id` y defensa contra *Prompt Injection*.

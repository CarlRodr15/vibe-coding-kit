# Fase 2: Kit de Skills Propios (Livianos y Auditados)

En lugar de instalar decenas de plugins externos que consumen tokens en cada sesión, crearemos **4 skills propios** en `$HOME\.claude\skills\`.

Todos llevan `disable-model-invocation: true` en su encabezado: esto significa que **no gastan contexto en tu trabajo diario** y solo se cargan cuando tú los invocas manualmente con `/nombre-del-skill`.

## 2.1. Crear las carpetas de los 4 skills

Ejecuta en PowerShell:

```powershell
$skills = @("auditoria-seguridad", "auditoria-ui", "auditoria-rendimiento", "pre-lanzamiento")
foreach ($s in$skills) {
    mkdir "$HOME\.claude\skills\$s" -Force | Out-Null
}
```

---

## 2.2. Skill 1: `/auditoria-seguridad`

Abre con `code "$HOME\.claude\skills\auditoria-seguridad\SKILL.md"` y pega:

```markdown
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
```

---

## 2.3. Skill 2: `/auditoria-ui`

Abre con `code "$HOME\.claude\skills\auditoria-ui\SKILL.md"` y pega:

```markdown
---
name: auditoria-ui
description: Revisa la interfaz de usuario para eliminar defectos típicos de código generado por IA (responsive, estados de carga, Ley de Hick, tokens y accesibilidad WCAG / NTC 5854).
disable-model-invocation: true
---

Actúa como especialista en Diseño UI/UX y Accesibilidad Web (WCAG 2.1 AA / NTC 5854). Audita los componentes y páginas del frontend sin editar aún.

## Checklist obligatorio a revisar

1. **Estados de interfaz completos**
   - ¿Todas las vistas asíncronas muestran *skeletons* o loaders claros en lugar de pantallas vacías o saltos bruscos?
   - ¿Existen estados explícitos para **vacío**, **error** (con acción de reintento) y **éxito**?
2. **Estados de interacción**
   - Revisar que botones, enlaces e inputs definan claramente `hover`, `focus-visible`, `active` y `disabled` (evitar doble envío en formularios).
3. **Responsive real**
   - Detectar anchos fijos, tablas desbordadas o textos cortados para los tres puntos críticos: móvil (`375px`), tablet (`768px`) y escritorio (`1280px+`).
4. **Ley de Hick y limpieza visual**
   - Señalar exceso de texto de relleno, subtítulos redundantes o tarjetas sobrecargadas de botones que compitan con la acción principal.
   - Detectar cualquier testimonio, estadística o dato comercial inventado que deba eliminarse.
5. **Tokens y consistencia**
   - Identificar colores hexadecimales sueltos, espaciados inconsistentes o estilos duplicados fuera de los tokens/variables del tema (incluido modo oscuro si aplica).
6. **Accesibilidad (WCAG / NTC 5854)**
   - Verificar atributos `alt` en imágenes, `<label>` o `aria-label` en inputs y botones con solo ícono.
   - Comprobar contraste de texto, jerarquía semántica de encabezados (`h1` -> `h2` -> `h3`) y navegación completa por teclado (`Tab`, `Enter`, `Escape` en modales).
7. **Detalles de cierre**
   - Confirmar existencia de `favicon` y página `404` personalizada.

## Formato de salida obligatorio

Lista los hallazgos agrupados por **Impacto Alto** y **Mejora Visual**, indicando archivo exacto y el cambio mínimo recomendado. Pregunta qué bloque quieres corregir primero.
```

---

## 2.4. Skill 3: `/auditoria-rendimiento`

Abre con `code "$HOME\.claude\skills\auditoria-rendimiento\SKILL.md"` y pega:

```markdown
---
name: auditoria-rendimiento
description: Detecta cuellos de botella de escalabilidad en base de datos, backend y frontend (paginación, N+1, índices, bulk inserts, compresión y recursos pesados).
disable-model-invocation: true
---

Actúa como ingeniero de rendimiento y escalabilidad. Analiza el backend, el esquema de base de datos y el frontend para prevenir fallos al crecer el tráfico. No modifiques archivos todavía.

## Checklist obligatorio a revisar

1. **Paginación obligatoria**
   - Revisar todos los `findMany` o endpoints `GET` de listados: alertar cualquiera que devuelva todos los registros sin límite máximo (`take`/`skip` o paginación por cursor).
2. **Consultas N+1 y sobre-selección**
   - Detectar consultas a base de datos dentro de bucles (`for`, `map`, `forEach`).
   - Sugerir `include` o `select` acotado para no traer columnas pesadas ni campos sensibles innecesarios.
3. **Índices en base de datos**
   - Cruzar las cláusulas `where`, `orderBy` y claves foráneas más usadas contra los `@@index` definidos en `schema.prisma` (o migraciones SQL). Señalar índices faltantes.
4. **Escrituras en lote**
   - Identificar inserciones o actualizaciones repetitivas fila por fila que deban convertirse en `createMany` / transacciones en lote.
5. **Red, caché y servidor**
   - Verificar compresión HTTP (`compression` en Express o proxy) para respuestas JSON.
   - Detectar regeneración innecesaria de datos pesados en cada petición o llamadas redundantes a APIs externas.
6. **Frontend y recursos**
   - Revisar imágenes sin optimizar (sugerir WebP y `loading="lazy"`), dependencias innecesariamente pesadas en `package.json` y llamadas duplicadas en `useEffect`.

## Formato de salida obligatorio

Entrega una tabla ordenada por impacto en escalabilidad (`Archivo`, `Problema`, `Efecto con 1.000+ usuarios`, `Corrección concreta`). Espera aprobación antes de aplicar cambios.
```

---

## 2.5. Skill 4: `/pre-lanzamiento`

Abre con `code "$HOME\.claude\skills\pre-lanzamiento\SKILL.md"` y pega:

```markdown
---
name: pre-lanzamiento
description: Ejecuta la revisión integral antes de publicar una web, SaaS, app o servicio en producción (infraestructura, privacidad/Ley 1581, SEO si aplica, observabilidad y cierre técnico).
disable-model-invocation: true
---

Actúa como líder técnico de lanzamientos (*Release Manager*). Antes de auditar, identifica (o pregunta brevemente) el tipo de proyecto: **A) Sitio web público/directorio**, **B) App SaaS/privada**, **C) Herramienta interna/institucional** o **D) App móvil**.

## Checklist de verificación

1. **Estabilidad y operación**
   - Verificar existencia de endpoint `/health` (estado del servidor y conexión a BD).
   - Confirmar que el proyecto compila sin errores de TypeScript/lint y que los tests críticos pasan.
   - Validar que `.env.example` contenga todas las variables que usa el código.
   - Revisar que el manejo de errores registre logs estructurados en el servidor.
2. **Formularios y protección contra abuso**
   - Todo formulario público debe tener protección antispam (campo *honeypot* o Cloudflare Turnstile/captcha) y validación en servidor.
3. **Privacidad y cumplimiento (referencia Colombia: Ley 1581 de 2012)**
   - Si recolecta datos personales: verificar existencia de enlace visible a Política de Privacidad, checkbox de autorización expresa de tratamiento de datos y canal de contacto para consulta/supresión.
   - Si envía correos: confirmar mecanismo de baja/desuscripción y recordatorio de configurar DNS (**SPF, DKIM, DMARC**).
   - Confirmar que no existan scripts de *session replay* grabando campos de contraseñas o datos personales.
4. **SEO e indexación (según visibilidad)**
   - **Si es público:** verificar `title` y `meta description`, Open Graph, `sitemap.xml`, `robots.txt` permitiendo indexación, `favicon` y página `404`.
   - **Si es privado/interno:** confirmar que `robots.txt` o meta `noindex` bloquee rastreadores.
5. **Despliegue limpio**
   - Revisar URLs hardcodeadas de `localhost` en frontend o backend.
   - Verificar política de CORS para los dominios finales (`tudominio.com`, `app.tudominio.com`, `api.tudominio.com`).

## Formato de salida obligatorio

Presenta una lista con estado `[LISTO]`, `[FALTA]` o `[NO APLICA]` y enumera en orden exacto las acciones pendientes antes de publicar.
```

---

## Checklist de verificación — Fase 2

- [ ] Existen las 4 subcarpetas dentro de `$HOME\.claude\skills\`.
- [ ] Cada subcarpeta contiene su archivo `SKILL.md` en UTF-8 con el bloque `---` (YAML frontmatter) al inicio.
- [ ] Todos incluyen `disable-model-invocation: true` para proteger tu cupo de tokens del plan Pro.

## Cobertura Ampliada de los 4 Skills (v1.1)
- `/auditoria-seguridad`: suma revocación de sesiones al cambiar clave, expiración de tokens, límite por IP, anti-enumeración, limpieza EXIF, buckets privados con Presigned URLs, filtro `deleted_at IS NULL`, bloqueo de `CORS: *` y aislamiento de contexto IA.
- `/auditoria-ui`: suma lista anti-cliché de estética IA genérica, mínimo táctil `44x44px`, prevención FOUT/CLS, `prefers-reduced-motion` y prohibición de *preloaders* artificiales.
- `/auditoria-rendimiento`: valida subidas directas con Presigned URLs (sin pasar archivos grandes por el backend/Vercel).
- `/pre-lanzamiento`: suma SPF/DKIM/DMARC, anti-spam (Turnstile/*honeypot*), bloqueo real de cookies antes del consentimiento, Ley 1581 (casilla sin pre-marcar + log + licencias), límites de hosting y checklist App Store / Google Play.

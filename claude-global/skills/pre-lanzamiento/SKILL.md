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

## Verificaciones Legales, Correo, Hosting y Tiendas Móviles (v1.1)
- **Cumplimiento legal (Ley 1581 de 2012):** Política de Privacidad y Términos visibles, **casilla de aceptación sin pre-marcar** con log auditable (`user_id`, fecha, versión), consentimiento separado para marketing/baja, retención/eliminación de datos y licencias verificadas (fuentes, imágenes, open-source).
- **Cookies y rastreadores:** Bloqueo real de scripts de analítica/marketing hasta que el usuario otorgue consentimiento expreso.
- **Web, correo y anti-spam:** Registros DNS **SPF, DKIM y DMARC** configurados si el dominio envía correos; protección anti-spam en formularios públicos (Cloudflare Turnstile o *honeypot*); HTTPS forzado, enlaces rotos revisados, `robots.txt`/`sitemap.xml`/meta etiquetas/JSON-LD verificados (confirmar sin `noindex` accidental y probar `site:tudominio.com`) y canal visible de soporte/contacto.
- **Límites de hosting:** Confirmar que proyectos comerciales o institucionales **no** estén en Vercel Hobby (prohíbe uso comercial) ni con backend productivo en Render Free (hiberna tras 15 min).
- **Si incluye App Móvil (App Store / Google Play):** Flujo in-app para eliminar cuenta y datos, credenciales demo activas para revisores, permisos justificados antes de solicitarlos, pruebas en dispositivo real sin crashes/teclado tapando inputs y enlace público a la Política de Privacidad.

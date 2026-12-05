# Fase 6: Checklist Maestro de Despliegue, Seguridad y Operación

Revisión obligatoria antes de publicar cualquier página web, aplicación o software en producción.

## 6.1. Arquitectura de dominio e infraestructura

- [ ] **Separación de entornos:** Entorno local de desarrollo completamente separado de la base de datos de producción.
- [ ] **Subdominios ordenados** *(si aplica)*:
  - `tudominio.com` -> Landing / sitio informativo.
  - `app.tudominio.com` -> Aplicación web (CNAME).
  - `api.tudominio.com` -> Backend / API.
- [ ] **HTTPS activo** en todos los dominios y subdominios (redirección automática de HTTP a HTTPS).
- [ ] **Variables de entorno** cargadas únicamente en el panel del hosting (Vercel, Render o archivo protegido en servidor Linux), nunca en el repositorio.
- [ ] **Respaldos de base de datos:** Backup automático activado y respaldo manual tomado antes de aplicar cualquier migración en producción.

## 6.2. Auditoría técnica y de seguridad final

- [ ] Ejecutar `/auditoria-seguridad` y resolver todos los hallazgos **CRÍTICOS** y **ALTOS**.
- [ ] Ejecutar `/auditoria-rendimiento` (paginación, cero N+1, índices en Prisma, compresión HTTP).
- [ ] Ejecutar `/auditoria-ui` (responsive 375/768/1280px, skeletons, teclado, contraste, `404`, `favicon`).
- [ ] **Prueba manual Anti-IDOR:** Iniciar sesión con Usuario A e intentar consultar/editar un recurso de Usuario B cambiando el ID en la URL o petición -> debe responder `403` o `404`.
- [ ] **Supabase RLS verificado manualmente:** Revisar en el panel de Supabase que **todas** las tablas tengan RLS activado y ninguna tabla sensible sea legible desde la clave pública `anon`.
- [ ] **CORS en producción:** Confirmar que solo acepta tus dominios reales (sin `origin: '*'`).
- [ ] **Errores seguros:** Provocar un error controlado en producción y confirmar que **no** expone *stack traces* ni consultas SQL.
- [ ] **Dependencias:** Ejecutar `npm audit --omit=dev` y corregir vulnerabilidades críticas/altas.
- [ ] **CI en verde:** El flujo de GitHub Actions pasa sin errores en la rama `main`.

## 6.3. Correos y formularios públicos *(si aplica)*

- [ ] **Antispam activo** en todos los formularios públicos (*honeypot* o Cloudflare Turnstile) + validación en servidor.
- [ ] **Subdominio dedicado para correos** (ej. `mail.tudominio.com` para transaccionales) con registros DNS verificados:
  - [ ] **SPF**
  - [ ] **DKIM**
  - [ ] **DMARC**
- [ ] Enlace funcional de **desuscripción** en correos de boletines o notificaciones no esenciales.

## 6.4. Privacidad y cumplimiento legal (Colombia — Ley 1581 de 2012)

- [ ] **Política de Tratamiento de Datos Personales** y Términos de Uso publicados y enlazados en el pie de página y formularios.
- [ ] **Autorización expresa (checkbox sin premarcar)** antes de registrar datos personales de usuarios.
- [ ] Canal visible para que el titular ejerza derechos de consulta, corrección o supresión de datos.
- [ ] Sin herramientas de grabación de pantalla (*session replay*) activas sobre formularios de login o datos sensibles.
- [ ] Si se publica en **Google Play / App Store:** etiquetas de privacidad declaradas con exactitud (permisos, analítica y datos recolectados).

## 6.5. Visibilidad (SEO) y observabilidad

- [ ] **Si es web pública:**
  - [ ] `title`, `meta description` y etiquetas Open Graph configuradas.
  - [ ] `robots.txt` permitiendo rastreo y `sitemap.xml` generado.
  - [ ] Dominio verificado en **Google Search Console** y sitemap enviado.
  - [ ] Sin enlaces rotos y con imágenes comprimidas (WebP).
- [ ] **Si es app interna o privada:**
  - [ ] `robots.txt` (`Disallow: /`) o meta `noindex` configurados para evitar indexación en buscadores.
- [ ] **Monitoreo en vivo:**
  - [ ] Endpoint `/health` respondiendo `200 OK` (opcional: monitor gratuito de caídas tipo UptimeRobot).
  - [ ] Seguimiento de errores en producción activo (logs del servidor o Sentry en plan gratuito).

---

## Orden de ejecución recomendado al finalizar el proyecto

1. Correr `/auditoria-seguridad`, `/auditoria-ui` y `/auditoria-rendimiento` en la rama `dev`.
2. Corregir hallazgos y verificar que GitHub Actions pase en verde.
3. Correr `/pre-lanzamiento`.
4. Hacer merge a `main`, desplegar y ejecutar las pruebas manuales de esta lista en el dominio final.

## Checklist Reforzado de Cumplimiento, Correo, Hosting y Móvil (v1.1)
- [ ] **Legal (Ley 1581):** Casilla de aceptación sin pre-marcar + log auditable, política visible, retención/borrado de datos y licencias de fuentes/imágenes/open-source verificadas.
- [ ] **Cookies y SEO:** Analítica/trackers bloqueados hasta consentimiento; HTTPS forzado, enlaces rotos revisados, `robots.txt`, `sitemap.xml`, JSON-LD y prueba `site:tudominio.com` sin `noindex` accidental.
- [ ] **Correo y anti-spam:** Registros **SPF, DKIM y DMARC** activos; formularios públicos protegidos con Turnstile o *honeypot*; canal visible de contacto/soporte.
- [ ] **Hosting comercial:** Confirmar cumplimiento de términos (no Vercel Hobby en proyectos comerciales; no Render Free para APIs productivas activas).
- [ ] **App Móvil (si aplica):** Borrado de cuenta in-app, usuario demo para revisores, permisos justificados y prueba en dispositivo real sin solapamiento de teclado.

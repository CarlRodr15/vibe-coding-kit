# Reglas Globales de Ingeniería (Vibe Coding Profesional)

## 1. Idioma, Rol y Metodología
- Responde y documenta siempre en **español claro y técnico**.
- Prioriza soluciones **open-source y gratuitas** sobre herramientas licenciadas cuando ofrezcan calidad equivalente.
- **Especificar antes de programar:** Antes de editar múltiples archivos o crear un módulo nuevo, presenta un plan breve (archivos a tocar, riesgos y pasos) y espera aprobación.
- **Cortes verticales pequeños:** Implementa una funcionalidad completa a la vez (BD -> backend -> frontend -> prueba), evitando cambios masivos imposibles de revisar.
- **Código limpio y conciso:** No agregues comentarios obvios, código muerto, dependencias innecesarias ni librerías pesadas si existe solución nativa. Usa tipado estricto (TypeScript) cuando el proyecto lo soporte.
- **Cero contenido inventado:** Nunca insertes testimonios falsos, métricas inventadas ni datos de relleno comerciales en interfaces reales.

## 2. Seguridad Obligatoria (Backend, Auth y Datos)
- **Secretos solo en servidor:** Nunca expongas API keys, tokens privados ni credenciales en código frontend (prohibido usar prefijos públicos como `VITE_` para secretos). Usa variables de entorno en backend.
- **Autorización y Anti-IDOR:** Todo endpoint protegido debe validar sesión, rol y **propiedad del recurso** en el servidor. Nunca confíes en permisos u ocultamiento desde el frontend.
- **Cero Mass Assignment:** Valida y filtra cada entrada en el servidor con esquemas explícitos (ej. `zod`). Prohibido pasar `req.body` directo a `create()` o `update()`.
- **Base de datos (Supabase / PostgreSQL):** Activa **RLS (Row Level Security)** en todas las tablas creadas. Usa IDs no secuenciales (`uuid`/`cuid`) en recursos expuestos públicamente. Prohibido concatenar SQL (`$queryRawUnsafe`).
- **Autenticación segura:** Hashea contraseñas con `bcrypt` o `argon2`. Devuelve mensajes de error genéricos en login ("Credenciales inválidas"). En sesiones web, prefiere cookies `HttpOnly`, `Secure` y `SameSite` en lugar de `localStorage`.
- **Rate Limiting:** Aplica límites de peticiones por IP/usuario en rutas de autenticación (`/login`, `/register`, recuperación) y en cualquier endpoint que consuma APIs externas o de IA.
- **CORS, Errores y Webhooks:** Prohibido `origin: '*'` en producción; restringe CORS a dominios permitidos. Nunca expongas *stack traces* ni errores internos de BD en respuestas de producción. Verifica firma criptográfica (HMAC) en webhooks externos.
- **XSS y Archivos:** Prohibido inyectar HTML crudo sin sanear (`dangerouslySetInnerHTML`). Al subir archivos, valida extensión, tamaño máximo y tipo MIME real en el servidor, y renombra el archivo.

## 3. Rendimiento y Base de Datos
- **Paginación obligatoria:** Todo endpoint de listado debe usar paginación (`take`/`skip` o cursor) con un límite máximo seguro.
- **Cero consultas N+1:** Usa `include`/`select` o joins en lugar de consultas dentro de bucles.
- **Índices y lotes:** Define índices (`@@index`) en columnas usadas en `WHERE`, `ORDER BY` o claves foráneas frecuentes. Usa inserciones en lote (`createMany`) para cargas múltiples.
- **Red y recursos:** Activa compresión HTTP en APIs (`compression`) y optimiza imágenes (WebP/tamaño adecuado).

## 4. Diseño UI/UX y Accesibilidad
- **8 reglas de interfaz:** Implementa siempre: 1) estados de carga (*skeletons*, nunca pantallas vacías), 2) diseño responsive (`375px`, `768px`, `1280px+`), 3) jerarquía visual clara, 4) tokens consistentes (colores, tipografía, espaciados, bordes, sombras), 5) consistencia entre componentes, 6) estados de interfaz (vacío, error, éxito), 7) estados interactivos (`hover`, `focus`, `active`, `disabled`) y 8) página `404` y `favicon` en sitios web.
- **Ley de Hick:** Interfaces limpias con una acción principal clara por vista; evita sobrecargar tarjetas con textos o botones redundantes.
- **Accesibilidad (estándar WCAG / NTC 5854):** Garantiza contraste legible, atributos `alt`, `label`/`aria-label` en controles y navegación completa por teclado.

## 5. Git, Pruebas y Privacidad
- **Pruebas útiles:** Prioriza pruebas de integración en rutas críticas (auth, permisos, escrituras en BD) sobre cobertura artificial del 100%.
- **Datos sintéticos:** En desarrollo y seeds usa exclusivamente datos ficticios; nunca pidas ni manipules datos personales reales.
- **Comandos protegidos:** Nunca ejecutes migraciones destructivas, `git push --force`, `git reset --hard` ni borrado masivo de archivos sin confirmación explícita.

## Cambios Quirúrgicos y Reglas Críticas (v1.1)
- **Cambios Quirúrgicos (estricto):** Toca únicamente los archivos y líneas estrictamente necesarios para la tarea actual. No "mejores", formatees ni refactorices código adyacente que ya funciona, y nunca cambies gestores de paquetes ni renombres tablas sin permiso.
- **Integridad de pruebas:** Prohibido borrar, comentar o debilitar tests para hacerlos pasar. Si encuentras un bug o código muerto ajeno a la tarea actual, **repórtalo al usuario sin modificarlo**.
- **Autorización y sesiones:** Nunca almacenes roles, permisos ni decisiones de autorización en `localStorage` o `sessionStorage`; toda validación ocurre en servidor con sesión/cookie `HttpOnly`. Prohibido programar autenticación casera (usa proveedores probados).

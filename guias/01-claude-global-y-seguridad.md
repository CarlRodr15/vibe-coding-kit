# Fase 1: Sistema Operativo Global de Claude Code

Configuración global en `$HOME\.claude\` (`C:\Users\<TU_USUARIO>\.claude\`) que aplica automáticamente a todos tus proyectos.

> **Criterio de ahorro en Plan Pro:** Todo lo que pongas en `~/.claude/CLAUDE.md` se carga al inicio de cada sesión. Se mantiene denso y sin relleno (~80 líneas) para maximizar calidad con mínimo consumo de tokens.

## 1.1. Crear la estructura de carpetas

Ejecuta en PowerShell:

```powershell
mkdir "$HOME\.claude\skills" -Force
```

## 1.2. Crear `~/.claude/CLAUDE.md`

Abre el archivo con `code "$HOME\.claude\CLAUDE.md"` y pega el siguiente contenido:

```markdown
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
```

## 1.3. Crear `~/.claude/settings.json` (Escudo de permisos)

Bloquea lectura/escritura de secretos reales y comandos destructivos, manteniendo visible `.env.example` para referencia de variables.

Abre el archivo con `code "$HOME\.claude\settings.json"` y pega:

```json
{
  "permissions": {
    "deny": [
      "Read(.env)",
      "Read(.env.local)",
      "Read(.env.development)",
      "Read(.env.staging)",
      "Read(.env.production)",
      "Read(**/.env)",
      "Read(**/.env.local)",
      "Read(**/.env.development)",
      "Read(**/.env.staging)",
      "Read(**/.env.production)",
      "Edit(.env)",
      "Edit(.env.local)",
      "Edit(.env.production)",
      "Edit(**/.env)",
      "Write(.env)",
      "Write(.env.local)",
      "Write(.env.production)",
      "Write(**/.env)",
      "Read(**/*.pem)",
      "Read(**/*.key)",
      "Read(**/*.p12)",
      "Read(**/*id_rsa*)",
      "Read(**/*id_ed25519*)",
      "Bash(rm -rf *)",
      "Bash(Remove-Item -Recurse -Force *)",
      "Bash(git push --force*)",
      "Bash(git push -f*)",
      "Bash(git reset --hard*)",
      "Bash(npx prisma migrate reset*)",
      "Bash(prisma migrate reset*)"
    ]
  }
}
```

## 1.4. Validar la sintaxis del JSON

```powershell
Get-Content "$HOME\.claude\settings.json" -Raw | ConvertFrom-Json | Out-Null; Write-Host "settings.json válido" -ForegroundColor Green
```

## Checklist de verificación — Fase 1

- [ ] Carpeta `$HOME\.claude\skills\` creada.
- [ ] Archivo `$HOME\.claude\CLAUDE.md` guardado en UTF-8. - [ ] Archivo `$HOME\.claude\settings.json` guardado y validado sin errores JSON.
- [ ] Documentos `00-setup-entorno-local.md` y `01-claude-global-y-seguridad.md` guardados en `$HOME\vibe-coding-kit\`.

## Regla de Cambios Quirúrgicos y Protección de Sesiones (v1.1)
- **`claude-global/CLAUDE.md`** incorpora la regla de **Cambios Quirúrgicos** (Andrej Karpathy): el agente solo edita las líneas requeridas por la tarea, no refactoriza código sano adyacente, no debilita ni borra tests y reporta hallazgos externos sin tocarlos.
- Prohíbe explícitamente almacenar roles o permisos en `localStorage`/`sessionStorage` y construir sistemas de autenticación caseros.

# Fase 5: Activación de Claude Pro y Ritual Diario de Desarrollo

Guía de bolsillo para sacar el máximo provecho al plan **Claude Pro ($20 USD/mes)** sin chocar con el límite de uso cada 5 horas.

## 5.1. Activación correcta (ahorro y configuración)

1. **Suscríbete siempre desde el navegador web en `claude.ai`** (nunca desde la App Store de iPhone para evitar sobrecargos de tienda).
2. Abre tu proyecto en VS Code (o navega a la carpeta en PowerShell) y autentica tu cuenta:
   - **En VS Code:** Abre el panel de la extensión **Claude Code** e inicia sesión.
   - **En terminal:** Ejecuta `claude` dentro de la carpeta del proyecto y completa el login en el navegador.

## 5.2. Comandos de bolsillo de Claude Code

| Comando / Atajo | Para qué sirve | Cuándo usarlo |
| :--- | :--- | :--- |
| `/clear` | Borra el historial de la sesión actual | **Obligatorio** cada vez que termines un corte o cambies de tarea. |
| `/compact` | Comprime el historial en un resumen corto | Si una misma tarea se alarga demasiado y no quieres perder el hilo. |
| `/model` | Cambia entre **Sonnet** y **Opus** | **Sonnet** para el 80% del código; **Opus** solo para arquitectura o bugs complejos. |
| `Shift + Tab` | Alterna al **Modo Plan** (solo lee y planea, no edita) | Al inicio de cada módulo nuevo para aprobar el plan antes de tocar archivos. |
| `@archivo` | Apunta a archivos específicos (ej. `@SPEC.md`) | Siempre que sepas qué archivo tocar; evita que escanee todo el repo. |
| `/auditoria-seguridad` | Ejecuta tu skill propio de seguridad | Al terminar Auth, módulos sensibles o antes de hacer merge a `main`. |
| `/auditoria-ui` | Ejecuta tu skill propio de UI y accesibilidad | Al terminar las vistas principales del frontend. |
| `/auditoria-rendimiento` | Ejecuta tu skill propio de escalabilidad | Al cerrar consultas de BD y listados importantes. |
| `/pre-lanzamiento` | Ejecuta tu skill de cierre de despliegue | Antes de pasar a producción. |

## 5.3. Ritual diario de desarrollo (Ciclo de Corte Vertical)

Repite exactamente estos 6 pasos por cada tarea de tu `PLAN.md`:

1. **Rama limpia:** Trabaja sobre `dev` o una rama `feature/nombre-modulo`.
2. **Contexto limpio:** Ejecuta `/clear` si vienes de otra tarea.
3. **Plan primero (Modo Plan):**
   > *"Lee `@SPEC.md` y `@PLAN.md`. Vamos a implementar únicamente el Corte X. Preséntame el plan de archivos a crear/modificar y los riesgos antes de escribir código."*
4. **Ejecución con Sonnet:** Aprueba o ajusta el plan y deja que implemente solo ese corte.
5. **Verificación real:**
   - Revisa los cambios con `git diff` (poniendo especial atención a auth, permisos, queries y CORS).
   - Prueba la funcionalidad manualmente en el navegador o con `curl`/Thunder Client.
   - Corre los tests críticos y el build (`npm run build`).
6. **Punto de guardado:**
   ```powershell
   git add .
   git commit -m "feat(modulo): descripcion breve del corte"
   ```
   Marca el corte como completado en `PLAN.md` y ejecuta `/clear`.

## 5.4. Cinco reglas para duplicar tu cupo de 5 horas en Pro

1. **Usa Sonnet por defecto:** Consume menos cuota que Opus y es excelente para componentes React, endpoints Express, esquemas Prisma y scripts.
2. **Cero sesiones eternas:** Arrastrar 40 mensajes multiplica los tokens en cada turno. Aplica `/clear` sin miedo: tu contexto importante ya vive en `CLAUDE.md`, `SPEC.md` y `PLAN.md`.
3. **No pegues logs de 500 líneas:** Pega únicamente el mensaje de error exacto y las 10-15 líneas relevantes del *stack trace*.
4. **MCPs solo cuando se usan:** No dejes servidores MCP conectados si estás haciendo tareas simples de texto o estilos.
5. **Documentos largos siempre en Markdown:** Convierte primero cualquier PDF/Word con `markitdown`.

## 5.5. Protocolo de emergencia (Cuando la IA entra en bucle)

Si Claude falla **2 veces seguidas** intentando corregir el mismo error:

1. **DETENTE.** No le pidas un tercer intento en el mismo hilo (solo empeorará el código y quemará tu cupo).
2. **Revierte el daño en 2 segundos:**
   ```powershell
   git status
   git restore .
   ```
3. **Aísla el problema:** Lee tú mismo el error real, reproduce el fallo en un caso mínimo y apunta el archivo exacto.
4. **Sesión fresca:** Ejecuta `/clear`, cambia a **Opus** (`/model`) si el bug es complejo y dale únicamente: el archivo implicado (`@archivo`), el error exacto y qué comportamiento esperas.

## Optimización Avanzada de Cuota Claude Pro y Agent Steering (v1.1)
- **Estrategia oficial `/advisor opus`:** Ejecuta `/advisor opus` al iniciar sesiones complejas para que **Sonnet** ejecute la programación diaria, **Opus** actúe únicamente como asesor en arquitectura, desbloqueo de bugs complejos o revisión final, y **Haiku** atienda subagentes livianos de búsqueda/lectura.
- **Agent Steering (*Always Steer Forward*):** Usa la sección `Decisiones Pendientes y Notas de Dirección` de `PLAN.md` para dejar decisiones asincrónicas sin interrumpir cortes verticales a mitad de camino.
- **Ahorro de tokens visuales:** Antes de adjuntar una captura de pantalla de error o UI, **recorta únicamente la zona afectada y comprímela** en vez de subir capturas de pantalla completa en alta resolución. Evita lanzar bucles de múltiples subagentes tomando capturas en paralelo en el Plan Pro.

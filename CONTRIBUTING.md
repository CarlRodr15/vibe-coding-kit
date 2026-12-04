# Guía de Contribución

Las mejoras en reglas de ingeniería, skills de auditoría, plantillas de CI y guías operativas son bienvenidas.

## Flujo de ramas y pruebas obligatorio

Este repositorio utiliza un entorno de pruebas antes de tocar la rama principal (`main`):

1. Crea una rama a partir de `dev`:
   - `feat/nombre-mejora` para nuevos skills, plantillas o reglas.
   - `fix/nombre-correccion` para ajustes de scripts o configuraciones.
   - `docs/nombre-doc` para mejoras en guías.
2. Mantén los principios del kit:
   - **Ahorro de tokens:** `claude-global/CLAUDE.md` debe mantenerse compacto y todo skill nuevo debe incluir `disable-model-invocation: true`.
   - **Seguridad primero:** nunca debilites las reglas `permissions.deny` de `claude-global/settings.json` ni subas credenciales, caché de Claude o archivos `.env` reales.
   - **Codificación:** guarda todos los archivos en UTF-8 sin BOM.
3. Ejecuta la suite automatizada en local antes de hacer push:

       python scripts/test-kit.py

4. Abre un **Pull Request** hacia `main` y verifica que **GitHub Actions CI** termine en verde antes del merge.
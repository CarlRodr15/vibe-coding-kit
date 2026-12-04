# Fase 4: Preparación de tus Primeros Proyectos (Antes de Pagar Pro)

Ejecuta esta guía en los **1 o 2 proyectos prioritarios** que quieres construir primero. Al terminar esta fase, podrás activar Claude Pro y empezar a generar código útil en menos de 5 minutos.

## 4.1. Inicializar repositorio limpio con ramas `main` y `dev`

```powershell
# Crear carpeta del proyecto (ejemplo)
mkdir "$HOME\proyectos\mi-proyecto"
cd "$HOME\proyectos\mi-proyecto"

# Inicializar Git en rama main
git init
git branch -M main

# Copiar plantillas desde tu kit
copy "$HOME\vibe-coding-kit\plantillas\CLAUDE.md" ".\CLAUDE.md"
copy "$HOME\vibe-coding-kit\plantillas\SPEC.md" ".\SPEC.md"
copy "$HOME\vibe-coding-kit\plantillas\PLAN.md" ".\PLAN.md"
mkdir ".github\workflows" -Force
copy "$HOME\vibe-coding-kit\plantillas\ci.yml" ".\.github\workflows\ci.yml"
```

## 4.2. Preparar `.gitignore` local y `.env.example`

Aunque ya tienes `.gitignore_global`, cada repositorio debe tener su propio `.gitignore` y un `.env.example` documentado:

```env
# Ejemplo de .env.example (SIN valores reales)
NODE_ENV=development
PORT=3000
DATABASE_URL="postgresql://usuario:clave@localhost:5432/mi_bd_dev"
JWT_SECRET="cambiar_por_cadena_larga_aleatoria"
FRONTEND_URL="http://localhost:5173"
```

> Crea tu `.env` real solo en local (y nunca lo subas a Git).

## 4.3. Convertir documentos de requerimientos a Markdown

Si tienes PDFs, documentos de Word, anexos técnicos o tablas en Excel sobre el proyecto:

```powershell
mkdir docs -Force
markitdown "ruta\requerimientos.pdf" -o "docs\requerimientos.md"
```

Revisa brevemente el `.md` generado y elimina páginas de relleno (portadas, encabezados repetidos o anexos irrelevantes) para ahorrar todavía más tokens.

## 4.4. Redactar `CLAUDE.md`, `SPEC.md` y `PLAN.md` gratis

Usa Claude Free (`claude.ai`) o un chat de asistencia para completar los tres archivos antes de pagar:
1. Define claramente **qué NO va en el MVP** (evita que el proyecto se vuelva infinito).
2. Define la **matriz de roles y permisos** antes de programar (previene el 80% de fallos de seguridad).
3. Divide el trabajo en **4 a 6 cortes verticales pequeños** en `PLAN.md`.

## 4.5. Definir política de datos sintéticos

Si el proyecto usará datos de personas, ciudadanos o clientes:
- Deja especificado en `SPEC.md` que el archivo `prisma/seed.ts` usará **únicamente datos ficticios** (ej. `usuario1@ejemplo.test`).
- Nunca copies dumps de bases de datos reales dentro de la carpeta del repositorio.

## 4.6. Primer commit base y rama de desarrollo

```powershell
git add .
git commit -m "chore: estructura base, especificaciones y CI"

# Conectar con tu repositorio remoto en GitHub y crear rama dev
git remote add origin [https://github.com/](https://github.com/)<TU_USUARIO>/<TU_REPO>.git
git push -u origin main
git checkout -b dev
git push -u origin dev
```

## Checklist de verificación — Fase 4

- [ ] Repositorio creado en GitHub con ramas `main` y `dev`.
- [ ] `CLAUDE.md`, `SPEC.md`, `PLAN.md` y `.env.example` completos y claros.
- [ ] Documentos externos convertidos a Markdown limpio dentro de `docs/`.
- [ ] Ningún secreto ni dato personal real dentro de la carpeta del proyecto.
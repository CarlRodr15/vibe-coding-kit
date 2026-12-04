# Fase 0: Setup Completo desde Cero en Windows (100% Gratuito)

Guía paso a paso para preparar un equipo Windows nuevo (sin herramientas previas) para trabajar con Vibe Coding profesional y Claude Code.

---

## 0.1. Preparar PowerShell (Paso obligatorio en Windows nuevo)

Por defecto, Windows bloquea los scripts locales de PowerShell, lo que impide ejecutar `npm` o `claude`.

1. Abre **PowerShell** (búscalo en el menú Inicio; no hace falta abrirlo como Administrador).
2. Ejecuta este comando y presiona `S` (Sí) si te pide confirmación:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 0.2. Instalar herramientas base desde cero (con `winget`)

Windows 10/11 incluye `winget`, que instala todo desde fuentes oficiales sin tener que descargar instaladores manualmente. Ejecuta estos comandos uno por uno en PowerShell (acepta los permisos de Windows si aparecen):

```powershell
# 1. Git for Windows (OBLIGATORIO: incluye Git Bash, requerido por Claude Code en Windows)
winget install -e --id Git.Git

# 2. Node.js LTS (necesario para React, Vite, Express, Prisma y Claude Code)
winget install -e --id OpenJS.NodeJS.LTS

# 3. Python 3.12 (versión más estable para MarkItDown y librerías en Windows)
winget install -e --id Python.Python.3.12

# 4. (Opcional pero recomendado) GitHub CLI para crear repos y PRs desde terminal
winget install -e --id GitHub.cli
```

> **Solo si aún no tienes Visual Studio Code (ícono azul):**
> ```powershell
> winget install -e --id Microsoft.VisualStudioCode
> ```

> **Si `winget` no funciona en tu equipo:** Descarga e instala manualmente desde sus páginas oficiales:
> - Git: `git-scm.com/download/win` (deja todas las opciones por defecto).
> - Node.js: `nodejs.org` (elige la versión **LTS**).
> - Python 3.12: `python.org/downloads` (**IMPORTANTE:** marca la casilla *"Add python.exe to PATH"* antes de dar clic en Install).

---

## 0.3. Reiniciar terminales y verificar instalaciones

**CRÍTICO:** Cierra completamente PowerShell y VS Code, y vuelve a abrir una ventana nueva de PowerShell para que Windows cargue las nuevas rutas (`PATH`).

Luego ejecuta:

```powershell
git -v
node -v
npm -v
python --version
pip --version
code -v
```

Todos los comandos deben responder con un número de versión sin errores rojos.

---

## 0.4. Configurar Git desde cero y `.gitignore` global

Reemplaza `"Tu Nombre"` y `"tu-correo@ejemplo.com"` por los datos exactos de tu cuenta de GitHub:

```powershell
# 1. Identidad de Git
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"

# 2. Buenas prácticas obligatorias en Windows
git config --global init.defaultBranch main
git config --global core.autocrlf true
git config --global core.longpaths true

# 3. Crear archivo .gitignore global (bloquea secretos y basura en TODOS tus repos)
@"
# Secretos y entorno (NUNCA subir a Git)
.env
.env.local
.env.development
.env.staging
.env.production
*.pem
*.key
*.p12
id_rsa*
id_ed25519*

# Dependencias y builds
node_modules/
dist/
build/
.next/
.vite/
coverage/

# Sistema y editor
.DS_Store
Thumbs.db
*.log
npm-debug.log*
.vscode/*.log
"@ | Out-File -FilePath "$HOME\.gitignore_global" -Encoding utf8

# 4. Activar el .gitignore global
git config --global core.excludesfile "$HOME\.gitignore_global"
```

### Conectar GitHub (Opcional ahora, necesario en Fase 4)

Si instalaste `GitHub.cli`, autentica tu cuenta una sola vez desde PowerShell:

```powershell
gh auth login
```
Elige: `GitHub.com` -> `HTTPS` -> `Yes` (autenticar Git) -> `Login with a web browser`.

---

## 0.5. Instalar Claude Code y extensiones base en VS Code

Instala el CLI, la extensión oficial y un set liviano de extensiones esenciales para desarrollo web full-stack (ninguna requiere suscripción para instalarse):

```powershell
# 1. Instalar Claude Code CLI global
npm install -g @anthropic-ai/claude-code

# 2. Verificar instalación (NO ejecutar todavía "claude" para loguearte)
claude --version

# 3. Extensión oficial de Claude Code en VS Code
code --install-extension anthropic.claude-code

# 4. Extensiones esenciales de VS Code (ligeras y gratuitas)
code --install-extension esbenp.prettier-vscode
code --install-extension dbaeumer.vscode-eslint
code --install-extension Prisma.prisma
code --install-extension bradlc.vscode-tailwindcss
```

---

## 0.6. Instalar MarkItDown (Ahorro de hasta 7x tokens)

Convierte PDFs, Word, Excel y PowerPoint a Markdown limpio antes de entregárselos a Claude:

```powershell
python -m pip install --upgrade pip
pip install "markitdown[all]"
```

**Verificar instalación:**

```powershell
markitdown --help
```

> Si PowerShell no reconoce `markitdown`, úsalo como `python -m markitdown archivo.pdf -o archivo.md`.

---

## 0.7. Crear tus carpetas de trabajo y documentación

```powershell
mkdir "$HOME\vibe-coding-kit\plantillas" -Force
mkdir "$HOME\proyectos" -Force
```

Guarda todas las guías (`00` a `06`) dentro de `$HOME\vibe-coding-kit\`.

---

## Solución rápida a los 3 errores típicos en Windows nuevo

1. **"El término `node` / `git` / `python` no se reconoce":** No cerraste y reabriste PowerShell después de `winget`. Cierra todas las ventanas de PowerShell/VS Code y ábrelas de nuevo.
2. **"No se puede cargar el archivo `npm.ps1` porque la ejecución de scripts está deshabilitada":** Vuelve a ejecutar el paso `0.1` (`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`).
3. **`python` abre la Microsoft Store en lugar de ejecutar Python:** Ve a *Configuración de Windows -> Aplicaciones -> Configuración avanzada de aplicaciones -> Alias de ejecución de aplicaciones* y desactiva los dos interruptores de **Instalador de aplicaciones (`python.exe` y `python3.exe`)**.

---

## Checklist de verificación — Fase 0

- [ ] `Set-ExecutionPolicy` configurado en `RemoteSigned` para `CurrentUser`.
- [ ] `git -v`, `node -v`, `npm -v`, `python --version` y `code -v` responden sin errores.
- [ ] `git config --global --list` muestra tu nombre, correo, `init.defaultbranch=main` y `core.excludesfile`.
- [ ] `claude --version` devuelve una versión válida.
- [ ] Extensión **Claude Code** instalada en VS Code.
- [ ] `markitdown --help` (o `python -m markitdown --help`) funciona.
- [ ] Carpetas `$HOME\vibe-coding-kit\plantillas` y `$HOME\proyectos` creadas.
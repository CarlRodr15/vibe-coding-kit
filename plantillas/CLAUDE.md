# Contexto del Proyecto: [NOMBRE DEL PROYECTO]

## Descripción breve
[Qué hace el sistema en 2-3 líneas y quiénes son sus usuarios].

## Stack técnico
- **Frontend:** [ej. React + Vite + TypeScript + Tailwind CSS]
- **Backend:** [ej. Node.js + Express + TypeScript + Zod]
- **Base de datos:** [ej. PostgreSQL (Supabase) + Prisma ORM]
- **Despliegue:** [ej. Vercel (web) / Render o VPS Linux (API)]

## Comandos principales
- Instalar: `npm install`
- Desarrollo: `npm run dev`
- Compilar (build): `npm run build`
- Lint / Typecheck: `npm run lint` / `npx tsc --noEmit`
- Pruebas: `npm test`
- Migraciones BD: `npx prisma migrate dev` / `npx prisma generate`

## Estructura de carpetas y arquitectura
- `src/routes/` -> Definición de endpoints y middlewares (auth, rate-limit).
- `src/controllers/` -> Validación de entrada (`zod`) y respuestas HTTP.
- `src/services/` -> Lógica de negocio pura.
- `src/repositories/` -> Consultas a Prisma/BD (paginadas, sin N+1).
- `src/middlewares/` -> Auth, manejo global de errores, CORS.

## Reglas específicas de este repositorio
- Documento de especificación vigente: leer `SPEC.md` y `PLAN.md` antes de crear módulos nuevos.
- [Agregar aquí restricciones propias: paleta institucional, modo offline, compatibilidad Safari iOS, hardware específico, etc.].
- Nunca tocar archivos fuera del módulo en curso sin preguntar.
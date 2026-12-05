# Plan de Construcción por Cortes Verticales — [NOMBRE DEL PROYECTO]

> Regla: Completar un corte, probarlo, hacer `git commit` y ejecutar `/clear` antes de pasar al siguiente.

- [ ] **Corte 0 — Base:** Estructura de carpetas, configuración TypeScript/lint, `.env.example`, `/api/health` y GitHub Actions CI.
- [ ] **Corte 1 — Datos y Auth:** Esquema Prisma + índices + RLS + seeds ficticios + registro/login seguro con rate limit y tests de integración.
- [ ] **Corte 2 — Módulo principal [Nombre]:** Migración -> Endpoints CRUD paginados con anti-IDOR -> Pantallas frontend con skeletons y estados -> Prueba crítica.
- [ ] **Corte 3 — Módulo secundario [Nombre]:** [Repetir flujo vertical].
- [ ] **Corte 4 — Auditorías:** Ejecutar `/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento` y `/pre-lanzamiento`.

## Decisiones Pendientes y Notas de Dirección (Agent Steering)

> **Regla *Always Steer Forward*:** Si durante un corte vertical surge una duda o decisión de producto no bloqueante, Claude la anota aquí junto con su opción recomendada y continúa avanzando. El usuario escribe su decisión en la columna correspondiente sin interrumpir el flujo en curso.

| ID | Fecha | Tema / Duda | Opción recomendada por Claude | Decisión del usuario | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| D-01 | YYYY-MM-DD | [Ej. Confirmar límite de peso para anexos PDF] | [Ej. 10 MB vía Presigned URL a R2] | [Pendiente] | Abierta |

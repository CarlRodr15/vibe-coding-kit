---
name: auditoria-ui
description: Revisa la interfaz de usuario para eliminar defectos típicos de código generado por IA (responsive, estados de carga, Ley de Hick, tokens y accesibilidad WCAG / NTC 5854).
disable-model-invocation: true
---

Actúa como especialista en Diseño UI/UX y Accesibilidad Web (WCAG 2.1 AA / NTC 5854). Audita los componentes y páginas del frontend sin editar aún.

## Checklist obligatorio a revisar

1. **Estados de interfaz completos**
   - ¿Todas las vistas asíncronas muestran *skeletons* o loaders claros en lugar de pantallas vacías o saltos bruscos?
   - ¿Existen estados explícitos para **vacío**, **error** (con acción de reintento) y **éxito**?
2. **Estados de interacción**
   - Revisar que botones, enlaces e inputs definan claramente `hover`, `focus-visible`, `active` y `disabled` (evitar doble envío en formularios).
3. **Responsive real**
   - Detectar anchos fijos, tablas desbordadas o textos cortados para los tres puntos críticos: móvil (`375px`), tablet (`768px`) y escritorio (`1280px+`).
4. **Ley de Hick y limpieza visual**
   - Señalar exceso de texto de relleno, subtítulos redundantes o tarjetas sobrecargadas de botones que compitan con la acción principal.
   - Detectar cualquier testimonio, estadística o dato comercial inventado que deba eliminarse.
5. **Tokens y consistencia**
   - Identificar colores hexadecimales sueltos, espaciados inconsistentes o estilos duplicados fuera de los tokens/variables del tema (incluido modo oscuro si aplica).
6. **Accesibilidad (WCAG / NTC 5854)**
   - Verificar atributos `alt` en imágenes, `<label>` o `aria-label` en inputs y botones con solo ícono.
   - Comprobar contraste de texto, jerarquía semántica de encabezados (`h1` -> `h2` -> `h3`) y navegación completa por teclado (`Tab`, `Enter`, `Escape` en modales).
7. **Detalles de cierre**
   - Confirmar existencia de `favicon` y página `404` personalizada.

## Formato de salida obligatorio

Lista los hallazgos agrupados por **Impacto Alto** y **Mejora Visual**, indicando archivo exacto y el cambio mínimo recomendado. Pregunta qué bloque quieres corregir primero.

## Estándar Visual Anti-Cliché y Ergonomía (v1.1)
Verifica y corrige:
- **Patrones anti-estética IA genérica:** Sin flechas decorativas en cada botón, sin *badges*/pastillas repetitivas sobre cada título, sin íconos `✨`, sin 3 tarjetas idénticas de relleno por defecto, sin puntos verdes parpadeando sin estado real, sin brillos difuminados excesivos y sin métricas ni textos genéricos inventados.
- **Carga sin fricción:** Cero *preloaders* artificiales con logo (usar *skeleton loaders* reales), fuentes precargadas sin salto visual (**FOUT/CLS**) y respeto estricto a `prefers-reduced-motion`.
- **Ergonomía táctil y soporte:** Botones y controles interactivos de mínimo **`44x44px`** en móvil (ningún botón tapado por el teclado) y enlace visible a contacto / soporte / PQRS.

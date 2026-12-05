---
name: auditoria-rendimiento
description: Detecta cuellos de botella de escalabilidad en base de datos, backend y frontend (paginación, N+1, índices, bulk inserts, compresión y recursos pesados).
disable-model-invocation: true
---

Actúa como ingeniero de rendimiento y escalabilidad. Analiza el backend, el esquema de base de datos y el frontend para prevenir fallos al crecer el tráfico. No modifiques archivos todavía.

## Checklist obligatorio a revisar

1. **Paginación obligatoria**
   - Revisar todos los `findMany` o endpoints `GET` de listados: alertar cualquiera que devuelva todos los registros sin límite máximo (`take`/`skip` o paginación por cursor).
2. **Consultas N+1 y sobre-selección**
   - Detectar consultas a base de datos dentro de bucles (`for`, `map`, `forEach`).
   - Sugerir `include` o `select` acotado para no traer columnas pesadas ni campos sensibles innecesarios.
3. **Índices en base de datos**
   - Cruzar las cláusulas `where`, `orderBy` y claves foráneas más usadas contra los `@@index` definidos en `schema.prisma` (o migraciones SQL). Señalar índices faltantes.
4. **Escrituras en lote**
   - Identificar inserciones o actualizaciones repetitivas fila por fila que deban convertirse en `createMany` / transacciones en lote.
5. **Red, caché y servidor**
   - Verificar compresión HTTP (`compression` en Express o proxy) para respuestas JSON.
   - Detectar regeneración innecesaria de datos pesados en cada petición o llamadas redundantes a APIs externas.
6. **Frontend y recursos**
   - Revisar imágenes sin optimizar (sugerir WebP y `loading="lazy"`), dependencias innecesariamente pesadas en `package.json` y llamadas duplicadas en `useEffect`.

## Formato de salida obligatorio

Entrega una tabla ordenada por impacto en escalabilidad (`Archivo`, `Problema`, `Efecto con 1.000+ usuarios`, `Corrección concreta`). Espera aprobación antes de aplicar cambios.

## Subida de Archivos Escalable (v1.1)
- Verifica que imágenes, videos y documentos PDF/Word de usuarios **NO pasen por el servidor de aplicación ni por funciones serverless** (límite de 4.5 MB en Vercel / riesgo de error `413` y saturación de RAM).
- Exige el patrón **Presigned URLs + almacenamiento directo (Cloudflare R2 / S3)** con CORS restringido y guardado únicamente de la clave/ruta en base de datos.

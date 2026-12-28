## Why

Habilitar un modelo de Vertex AI debe ser un cambio revisado, y ningún prompt debe llegar al modelo sin pasar por las políticas de contenido.

## What Changes

- Catálogo de modelos en `modelos/`: solo los aprobados se pueden pedir y llamar.
- Plantilla de Model Armor versionada y políticas sobre el prompt y la respuesta.
- Inventario y métricas de adopción desde `consumo/`.

## Capabilities

### New Capabilities
- `modelos-y-guardrails`: catálogo de modelos y filtrado de contenido en la pasarela.

## Impact

Requiere en `golden-path-infra` la API de Model Armor y sus permisos. Fuera de alcance: otros proveedores, modelo propio, plantillas de Sensitive Data Protection propias y endpoint regional.

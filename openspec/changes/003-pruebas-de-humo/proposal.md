## Why

Un despliegue en verde no demuestra que la pasarela proteja nada: hay que ver las respuestas reales.

## What Changes

- Un consumidor de prueba declarado en `consumo/`, con cuota pequeña.
- Workflow `humo`, a demanda, que comprueba cada control contra el endpoint publicado.

## Capabilities

### New Capabilities
- `pruebas-de-humo`: evidencia repetible de que los controles responden.

## Impact

Consume unos pocos cientos de tokens por ejecución. No guarda ni imprime credenciales.

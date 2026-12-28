## Why

El asistente y las skills del portal hacen muchas llamadas y necesitan leer pull requests y el usuario. Con 30 llamadas por minuto fallan.

## What Changes

- El MCP expone además las herramientas de contexto y pull requests, en solo lectura.
- La ráfaga del MCP pasa a 600 llamadas por minuto por identidad, admitiendo picos.

## Capabilities

### New Capabilities
- `herramientas-mcp`: herramientas y ráfaga del MCP de GitHub.

## Impact

Proxy `mcp-github`.

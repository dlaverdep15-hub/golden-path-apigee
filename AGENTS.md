# Reglas para agentes y personas

Configuración de Apigee del golden path: proxies, productos y cuotas. La infraestructura vive en `golden-path-infra`.

Este repositorio usa **Spec-Driven Development con OpenSpec**. La especificación manda.

## Flujo obligatorio

1. Proponer: `openspec/changes/<cambio>/` con `proposal.md`, `specs/`, `design.md` y `tasks.md`.
2. Validar: `openspec validate --all --strict`.
3. Confirmar la especificación en un commit **antes** del código.
4. Implementar solo lo que piden las tareas y marcar cada una cuando se **verifique**.
5. Abrir un pull request. Nunca subir código directo a `main`.
6. Tras fusionar y comprobar, archivar con `openspec archive <cambio>`.

## Reglas del repositorio

- Ninguna configuración de Apigee se cambia en la consola.
- Toda cuota tiene dueño, equipo y nivel de riesgo.
- Sin secretos ni datos reales en el repositorio.

## Why

Los proxies viven junto a la infraestructura y las cuotas junto al portal. La configuración de Apigee cambia a otro ritmo y la aprueban otras personas: necesita un solo lugar con gobierno propio.

## What Changes

- Los proxies, los productos, las cuotas y los consumidores pasan a este repositorio.
- Cada pull request valida las solicitudes contra una política y revisa los proxies.
- El despliegue sale solo de GitHub Actions, con identidad federada.

## Capabilities

### New Capabilities
- `configuracion-apigee`: la configuración de la pasarela como código.

## Impact

Fuera de alcance: crear la organización de Apigee y la red (golden-path-infra), Model Armor, Auth0 y los ambientes QA y desarrollo, que la organización de evaluación de la demostración no tiene configurados.

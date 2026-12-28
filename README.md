# golden-path-apigee

Toda la configuración de Apigee de la demostración. La infraestructura (organización, red, balanceador) está en `golden-path-infra`.

| Carpeta | Contiene |
| --- | --- |
| `proxies/` | Gemini, MCP de GitHub y salud |
| `identidad-apigee/` | Emisión de tokens cuando no hay tenant de Auth0 |
| `consumo/` | Un archivo por consumidor: dueño, riesgo, modelo y cuota |
| `politica/` | Reglas que valida cada pull request |

## Pedir una cuota

1. Copiar `ejemplos/soporte-ti.yaml` a `consumo/<nombre>.yaml`.
2. Abrir un pull request: corren los controles y aprueban los dueños (CODEOWNERS).
3. Al fusionar, `desplegar` aplica producto, consumidor y cuota.

## Ambientes

`integration` → `laboratory` → `main`. Una rama despliega solo si su ambiente de GitHub define `APIGEE_ENV`.

## Antes del primer despliegue

Admitir este repositorio en la federación de GCP y crear los secretos `WIF_PROVIDER` y `WIF_SERVICE_ACCOUNT`.

Declaración de IA: código y documentación generados con Claude; el autor debe revisarlos.

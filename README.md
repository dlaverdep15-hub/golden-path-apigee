# golden-path-apigee

Toda la configuración de Apigee de la demostración. La infraestructura (organización, red, balanceador) está en `golden-path-infra`.

| Carpeta | Contiene |
| --- | --- |
| `proxies/` | Gemini, MCP de GitHub y salud |
| `identidad-apigee/` | Emisión de tokens cuando no hay tenant de Auth0 |
| `modelos/` | Modelos de Vertex AI habilitados |
| `seguridad/` | Plantilla de Model Armor |
| `catalog/` | Inventario que lee el portal |
| `consumo/` | Un archivo por consumidor: dueño, riesgo, modelo y cuota |
| `politica/` | Reglas que valida cada pull request |

## Pedir una cuota

1. Copiar `ejemplos/soporte-ti.yaml` a `consumo/<nombre>.yaml`.
2. Abrir un pull request: corren los controles y aprueban los dueños (CODEOWNERS).
3. Al fusionar, `desplegar` aplica producto, consumidor y cuota.

## Habilitar o retirar un modelo

Agregar un archivo en `modelos/` o cambiar su `estado` a `retirado`, en un pull request. La pasarela solo acepta los aprobados.

## Orden de despliegue

1. `golden-path-infra`: `subir` (proyecto, red, balanceador, Apigee).
2. Este repositorio: `desplegar` (Model Armor, proxies, cuotas).
3. `golden-path-infra`: `aplicaciones` (portal y tableros).

## Ambientes

`integration` → `laboratory` → `main`. `main` despliega en `demo`; las otras ramas solo si definen `APIGEE_ENV`.

## Antes del primer despliegue

Admitir este repositorio en la federación de GCP y crear los secretos `WIF_PROVIDER` y `WIF_SERVICE_ACCOUNT`.

Declaración de IA: código y documentación generados con Claude; el autor debe revisarlos.

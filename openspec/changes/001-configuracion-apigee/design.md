## Decisiones

- Repositorio propio, separado de la infraestructura y del portal.
- Las solicitudes conservan el formato que ya genera el portal, en `consumo/`.
- Ramas `integration`, `laboratory` y `main`. Cada una usa un ambiente de GitHub; sin la variable `APIGEE_ENV` no despliega. En la demostración solo `main` la tiene.

## Alternativas descartadas

- Dejar la configuración dentro de `golden-path-infra`: mezcla aprobadores y ritmos de cambio.
- Usar apigeecli o Maven: los guiones actuales bastan para tres proxies.

## Riesgos

- Hasta retargetar las plantillas del portal, sus solicitudes siguen llegando a `golden-path-app`. No se deben usar los dos caminos a la vez.
- La federación de GCP debe admitir este repositorio antes del primer despliegue.

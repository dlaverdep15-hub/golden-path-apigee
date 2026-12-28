## Decisiones

- La llave secreta se lee de la API de Apigee durante la ejecución y se enmascara; no se guarda.
- El consumidor de prueba entra por el mismo camino que cualquier otro: PR, política y aprovisionamiento.
- La prueba de ráfaga usa `/salud`, que no llama a ningún modelo.

## Riesgos

- El certificado administrado puede tardar en activarse; la prueba espera hasta 20 minutos.
- El límite de Cloud Armor es aproximado: la ráfaga supera ampliamente las 300 peticiones por minuto.

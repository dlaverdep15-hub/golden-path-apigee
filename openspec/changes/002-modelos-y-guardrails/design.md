## Decisiones

- El catálogo genera la lista de rutas permitidas del proxy al desplegar.
- Una sola plantilla, `gp-gemini`, en modo inspeccionar y bloquear.
- Los tokens se cuentan antes de revisar la respuesta: el modelo ya los gastó.
- Solo ubicación `global`: es la que sirve a los modelos de la demostración. Con datos ficticios.

## Riesgos

- Model Armor revisa la última parte del último mensaje (valor por defecto de la política). El historial anterior no se revisa en esta versión.
- No entiende reglas de negocio arbitrarias.
- Sin probar contra GCP hasta el primer despliegue.

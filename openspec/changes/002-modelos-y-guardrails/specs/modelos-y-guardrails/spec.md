## ADDED Requirements

### Requirement: Catálogo de modelos
La pasarela MUST aceptar solo los modelos con estado `aprobado` en `modelos/`.

#### Scenario: Modelo fuera del catálogo
- **WHEN** se llama a un modelo que no está aprobado
- **THEN** la pasarela lo rechaza sin llamar a Vertex AI

#### Scenario: Retiro
- **WHEN** un modelo pasa a `retirado` y todavía hay consumidores que lo usan
- **THEN** el pull request falla

### Requirement: Prompt revisado antes del modelo
La pasarela SHALL enviar cada prompt a Model Armor después de autenticar y comprobar la cuota, y antes de llamar al modelo. Si Model Armor no responde, MUST fallar cerrado.

#### Scenario: Prompt que viola la política
- **WHEN** el prompt intenta una inyección de instrucciones
- **THEN** responde 400 y el modelo no se invoca

### Requirement: Respuesta revisada antes del consumidor
La pasarela SHALL revisar la respuesta del modelo antes de entregarla.

#### Scenario: Respuesta con contenido bloqueado
- **WHEN** la respuesta viola la plantilla
- **THEN** el consumidor recibe 400 y no el texto

## ADDED Requirements

### Requirement: Controles verificados contra el endpoint
El workflow MUST comprobar las respuestas reales de autenticación, modelos permitidos, contenido, cuota y borde, y fallar si alguna no coincide.

#### Scenario: Sin token
- **WHEN** se llama al modelo sin token
- **THEN** responde 401

#### Scenario: Modelo no aprobado
- **WHEN** se pide un modelo que no está en el catálogo
- **THEN** responde 403

#### Scenario: Prompt malicioso
- **WHEN** el prompt intenta anular las instrucciones
- **THEN** se bloquea y el modelo no responde

#### Scenario: Prompt válido
- **WHEN** un consumidor con cuota envía un prompt permitido
- **THEN** responde 200

#### Scenario: Cuota agotada
- **WHEN** el consumidor supera su cuota de tokens
- **THEN** responde 429

#### Scenario: Ataque conocido en el borde
- **WHEN** una petición lleva un patrón de Log4Shell
- **THEN** Cloud Armor responde 403

#### Scenario: Ráfaga desde una IP
- **WHEN** una IP supera el límite del borde
- **THEN** recibe 429

### Requirement: Sin credenciales en los registros
El workflow MUST NOT imprimir la llave secreta ni el token.

#### Scenario: Registro de la ejecución
- **WHEN** se revisa el registro
- **THEN** ambos aparecen enmascarados o no aparecen

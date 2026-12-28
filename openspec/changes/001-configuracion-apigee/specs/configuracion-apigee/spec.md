## ADDED Requirements

### Requirement: Fuente única
Proxies, productos, cuotas y consumidores MUST definirse en este repositorio.

#### Scenario: Cuota nueva
- **WHEN** un equipo necesita una cuota
- **THEN** la pide con un archivo en `consumo/` dentro de un pull request

### Requirement: Controles antes de fusionar
Cada pull request SHALL validar las solicitudes contra la política y revisar los proxies.

#### Scenario: Cuota fuera de rango
- **WHEN** una solicitud pide más de 1000000 de tokens
- **THEN** el control falla

#### Scenario: Datos personales sin riesgo alto
- **WHEN** una solicitud usa datos personales y declara riesgo medio
- **THEN** el control falla

### Requirement: Riesgo alto con segunda persona
Una solicitud de riesgo alto MUST tener la aprobación de alguien distinto del autor antes de aplicarse.

#### Scenario: Sin revisión
- **WHEN** se fusiona una solicitud alta sin aprobación
- **THEN** el despliegue no la aplica

### Requirement: Despliegue solo desde el pipeline
El despliegue SHALL ejecutarse desde GitHub Actions en `main`, con Workload Identity Federation y sin llaves guardadas.

#### Scenario: Fusión a main
- **WHEN** se fusiona un cambio en `proxies/` o `consumo/`
- **THEN** el pipeline lo aplica en Apigee

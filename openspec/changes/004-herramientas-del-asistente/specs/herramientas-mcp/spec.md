## ADDED Requirements

### Requirement: Herramientas de lectura para asistentes
El proxy del MCP MUST exponer contexto, repositorios y pull requests solo en lectura, con un límite de ráfaga por identidad.

#### Scenario: Skill con varias lecturas
- **WHEN** una identidad lee decenas de archivos seguidos
- **THEN** las lecturas se atienden sin agotar la ráfaga

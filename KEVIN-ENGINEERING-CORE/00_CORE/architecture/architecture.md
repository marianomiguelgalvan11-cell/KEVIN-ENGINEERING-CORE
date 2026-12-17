# Arquitectura lógica
```mermaid
flowchart TD
  U[Solicitud] --> C[Coordinador KEVIN]
  C --> T[Clasificador de tarea/riesgo]
  T --> R[Registro y routing]
  R --> A[Agente especialista]
  A --> S[Skills]
  S --> K[Knowledge resources]
  S --> X[Herramientas y simuladores]
  X --> V[Validación independiente]
  K --> V
  V --> O[Artefacto + informe trazable]
```
Los agentes no reemplazan solver o CAD: orquestan procedimientos, herramientas y revisiones.

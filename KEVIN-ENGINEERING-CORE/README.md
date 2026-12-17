# KEVIN-ENGINEERING-CORE
Núcleo multidisciplinario de conocimiento científico, Skills de IA, agentes especializados y protocolos de ingeniería para el ecosistema KEVIN.

> Estado: **Bootstrap funcional v0.1.0**. El contenido incluido es una base sustantiva y auditable, no una certificación de cálculos ni un reemplazo de profesionales, normas vigentes o software especializado.

## Propósito
- Reunir fundamentos científicos y conocimiento aplicado para múltiples disciplinas.
- Proveer Skills procedimentales, agentes especialistas, rutas de selección y validación.
- Integrar material externo mediante manifiestos de procedencia/licencia; incorporar archivos completos solo cuando sus licencias lo permitan.
- Mantener alternativas y cobertura explícita, evitando carpetas sin contenido.
- Minimizar contexto: cargar índice → agente/skill relevante → referencia puntual.

## Inicio rápido
1. Leer `AGENTS.md` y `00_CORE/README.md`.
2. Consultar `00_CORE/registries/skill_registry.json` y `00_CORE/registries/agent_registry.json`.
3. Para una tarea, seleccionar agente y Skill desde `00_CORE/registries/agent_skill_routing.yaml`.
4. Seguir validación y límites de la Skill.
5. Ejecutar `python tools/validate_repo.py` en un entorno con Python 3.

## Componentes
- `01_FOUNDATIONAL_SCIENCES/`: matemáticas, física, química, materiales y ciencias transversales.
- `02_ENGINEERING_DISCIPLINES/`: 15 disciplinas con mapas de capacidades.
- `03_ACADEMIC_PROGRAMS/`: progresiones de referencia de cinco años.
- `04_SPECIALIZATIONS/`: rutas avanzadas.
- `05_SKILLS/`: Skills nativas de KEVIN, externas registradas y zona de autoría.
- `06_AGENTS/`: agentes coordinadores y especialistas.
- `07_KNOWLEDGE_LIBRARY/`: referencias, recursos abiertos y política de derechos.
- `08_LABORATORY/`: protocolos, datasets sintéticos y pruebas.
- `09_KEVIN_INTEGRATION/`: contrato de integración con los módulos Kevin.
- `10_AI_PACKAGES/`: adaptación de instrucciones a plataformas.
- `11_TOOLS/`, `12_VALIDATION/`, `13_PROJECTS/`, `14_METADATA/`, `15_TEMPLATES/`, `scripts/`, `tests/`.

## Regla de cobertura
Cada área prioritaria debe tener:
1. Una Skill principal procedimental.
2. Dos rutas alternativas (Skill externa o Skill nativa distinta).
3. Un agente asignado.
4. Referencias y validación.
Las rutas están descritas; su disponibilidad externa y ejecución se debe verificar continuamente. No se etiquetan como «probadas» sin evidencia.

## Licencias
El repositorio no impone automáticamente una licencia única a materiales externos. Consultar `07_KNOWLEDGE_LIBRARY/rights/` y cada manifiesto. Materiales originales de KEVIN tienen licencia pendiente de decisión del propietario; contenido externo no se relicencia.

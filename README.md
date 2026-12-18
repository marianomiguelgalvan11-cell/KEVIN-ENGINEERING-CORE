# KEVIN-ENGINEERING-CORE

Repositorio de conocimiento científico y técnico, Skills y agentes especializados para asistir a las IA que trabajan en el ecosistema KEVIN.

## Uso con Claude Code

Desde la raíz del repositorio, indicá a Claude Code:

> Utiliza KEVIN-ENGINEERING-CORE como base de conocimiento técnico para esta tarea. Primero consulta `KEVIN-ENGINEERING-CORE/AGENTS.md`, luego el registro de agentes y la ruta de Skills correspondiente. Lee solamente los documentos necesarios para la tarea; no cargues todo el repositorio en el contexto. Aplica las validaciones, declara supuestos, unidades y límites, y no inventes resultados de simulaciones.

## Inicio

- Guía de agentes: [KEVIN-ENGINEERING-CORE/AGENTS.md](KEVIN-ENGINEERING-CORE/AGENTS.md)
- Manual de uso y estructura: [KEVIN-ENGINEERING-CORE/README.md](KEVIN-ENGINEERING-CORE/README.md)
- Registro de Skills: [skill_registry.json](KEVIN-ENGINEERING-CORE/00_CORE/registries/skill_registry.json)
- Registro de agentes: [agent_registry.json](KEVIN-ENGINEERING-CORE/00_CORE/registries/agent_registry.json)
- Enrutamiento agente–Skill: [agent_skill_routing.yaml](KEVIN-ENGINEERING-CORE/00_CORE/registries/agent_skill_routing.yaml)
- Validador: [validate_repo.py](KEVIN-ENGINEERING-CORE/tools/validate_repo.py)

## Validación

GitHub Actions valida automáticamente el repositorio en cada push y pull request. Para ejecutarlo localmente, desde la raíz:

```bash
python KEVIN-ENGINEERING-CORE/tools/validate_repo.py
```

El Core es una base de asistencia y aprendizaje; no sustituye cálculos comprobados, normas aplicables ni revisión profesional competente.

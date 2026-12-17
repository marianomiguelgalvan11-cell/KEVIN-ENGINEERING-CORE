# Espacio de autoría KEVIN
Para agregar una Skill propia:
1. Crear una carpeta con slug estable dentro de `05_SKILLS/authoring/`.
2. Copiar `15_TEMPLATES/SKILL_TEMPLATE.md` como `SKILL.md`.
3. Completar frontmatter, alcance, entradas, procedimiento, resultados, validación, seguridad y referencias.
4. Agregar ID al `skill_registry.json` y ruta alternativa en `agent_skill_routing.yaml`.
5. Crear caso de prueba y correr `python tools/validate_repo.py`.
6. Abrir PR/revisión antes de usarla en tareas de alto riesgo.

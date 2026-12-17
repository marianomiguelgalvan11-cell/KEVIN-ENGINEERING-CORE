# Skills
A Skill is a focused procedure with explicit trigger, inputs, workflow, outputs, alternatives, validation, safety and provenance.

## Layout
- `native/`: original KEVIN fallback Skills.
- `external/`: licensed integrated Skills; do not copy content before license review.
- `hybrid/`: adaptations only where upstream license permits and changes are tracked.
- `authoring/`: user-created Skills.
- `evaluations/`: skill tests and quality rubrics.

## Coverage guarantee design
Routing registry declares primary plus alternatives. Native Skills form an initial fallback layer. External repo candidates are in manifest/catalog and do not count as verified integrations until their files, license, dependencies and tests have been checked.

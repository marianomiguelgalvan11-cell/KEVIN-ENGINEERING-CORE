---
name: automation-review
description: Review PLC/control logic for hazards, sequence errors and maintainability.
---
# Automation logic review
**ID:** SK-AUTOMATION-REVIEW
**Type:** KEVIN native starter Skill
**Area:** Automation

## Scope
A structured workflow to support analysis and drafting. This is not certification or a substitute for domain professional judgment.

## Procedure
Inspect I/O map, states, transitions, interlocks, timers/counters, alarm handling, power loss/restart behavior and diagnostics; test abnormal cases; verify separation of process control from safety-rated logic; issue findings.

## Required output
- Task definition, input table, units and assumptions.
- Method and references used.
- Results with appropriate precision.
- Validation checks and evidence.
- Risks, uncertainties, missing data and next actions.

## Alternative routes
Use a sibling Skill in the same domain or a relevant external candidate from `07_KNOWLEDGE_LIBRARY/catalogs/external_skill_candidates.csv`. Confirm dependencies, license, availability and scope before invoking it.

## Safety and limitations
Stop if critical inputs are missing, hazard controls are unknown, or results could be used for high-consequence implementation without review. Explicitly mark preliminary work.

## References
Consult discipline knowledge notes and authoritative/open sources indexed under `07_KNOWLEDGE_LIBRARY`.

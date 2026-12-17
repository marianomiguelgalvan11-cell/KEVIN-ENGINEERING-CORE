---
name: secure-development
description: Review software workflows for secrets, permissions, input handling and supply chain risks.
---
# Secure development review
**ID:** SK-SECURE-DEVELOPMENT
**Type:** KEVIN native starter Skill
**Area:** Software/security

## Scope
A structured workflow to support analysis and drafting. This is not certification or a substitute for domain professional judgment.

## Procedure
Threat-model data, actors and interfaces; validate inputs; least privilege; avoid secret commits; pin dependencies and review licenses; log safely; inspect file handling and network access; test abuse cases.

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

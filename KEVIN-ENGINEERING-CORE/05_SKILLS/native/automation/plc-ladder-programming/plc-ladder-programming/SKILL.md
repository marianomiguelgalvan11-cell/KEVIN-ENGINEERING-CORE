---
name: plc-ladder-programming
description: Teach, design, document, and review vendor-neutral PLC Ladder Diagram (LD) logic using IEC 61131-3 concepts.
---
# PLC Ladder Diagram (LD) programming
**ID:** SK-PLC-LADDER
**Type:** KEVIN native Skill
**Area:** Industrial automation / PLC

## Mission
Guide Claude to explain and create readable, portable Ladder logic across PLC brands. Treat Ladder as a graphical representation of Boolean and sequential control; do not assume a vendor's instruction names, scan behavior, memory syntax, or hardware addressing are universal.

## Required workflow
1. Clarify process, operating modes, sequence, inputs/outputs, PLC family only when known, and desired deliverable (explanation, rung-by-rung design, pseudocode, vendor project, or review).
2. Build an I/O table: tag, description, data type, physical address if supplied, normal state, active state, fail behavior, and units for analog values. Never invent addresses.
3. Define permissives, interlocks, state transitions, alarms, reset conditions, startup/restart behavior, and manual/auto mode precedence before drafting rungs.
4. Explain each rung in plain Spanish: purpose, logical condition, output/result, and expected behavior. Label rung numbers and tags.
5. Prefer explicit, readable logic; avoid duplicate coils and hidden latch behavior. Explain seal-in circuits, set/reset latches, edge detection, timers, counters, comparison and arithmetic instructions, and branch/parallel paths.
6. Distinguish normally-open/closed contacts as logical tests of tag state from physical contact wiring. Do not conflate electrical contact type with Ladder instruction semantics.
7. State execution assumptions: cyclic scan, input image/output image, task rate, retentive/non-retentive memory, timer base, and edge behavior—verify against selected PLC manual.
8. Include a truth/transition table or concise pseudocode where it aids validation. For sequential processes, provide a state chart or step table before rungs.
9. Test expected operation plus faults: sensor stuck/offline, contradictory inputs, timeout, emergency stop signal, power loss, restart, reset, mode changes, and boundary values. Safety-rated E-stop and protective functions must be designed and validated separately by qualified personnel.
10. For vendor-specific conversion, map each neutral concept to the vendor's documented instruction and flag differences instead of claiming universal compatibility.

## Output template
- Scope and assumptions
- I/O/tag table
- Sequence/state table
- Ladder rung listing (rung number, logic narrative, tags, output/action)
- Interlocks, alarms, reset and restart policy
- Simulation test cases with expected results
- Brand-specific deviations / open questions

## Core concepts to teach
Boolean contacts and coils; series/parallel logic; rising/falling edge; seal-in; set/reset; TON/TOF/TP; CTU/CTD; compare/math; one-shot; subroutines/program organization; task/scan; analog scaling; PID at overview level; diagnostics; state machines.

## Limits and safety
Do not present generated logic as tested against physical equipment. Never bypass safeguards or recommend relying on ordinary PLC logic for safety-rated functions. Require risk assessment, hardware details, manuals, simulation, commissioning checks, and qualified review.

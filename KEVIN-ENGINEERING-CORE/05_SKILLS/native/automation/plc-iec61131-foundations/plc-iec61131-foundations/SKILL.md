---
name: plc-iec61131-foundations
description: Provide vendor-neutral PLC foundations, programming-language selection, data types, execution model, and block architecture based on IEC 61131-3.
---
# PLC vendor-neutral foundations (IEC 61131-3)
**ID:** SK-PLC-IEC61131
**Type:** KEVIN native Skill
**Area:** Industrial automation / PLC

## Objective
Teach Claude to coach the user from PLC fundamentals through practical programming without binding the lessons to one manufacturer. Prioritize Ladder Diagram (LD) and Function Block Diagram (FBD); introduce Structured Text (ST) as a supporting textual representation and Sequential Function Chart (SFC) for sequence modeling where applicable. Verify edition and vendor implementation before making standards claims.

## Teaching progression
1. PLC architecture: CPU, power supply, digital/analog I/O, local/remote racks, communications, scan/task cycle.
2. Process description -> sequence/state chart -> I/O list -> tag naming -> interlocks/permissives -> logic -> HMI/alarm plan -> tests.
3. Boolean logic, binary states, contacts/coils, branches, memory, edge detection, timers/counters.
4. Ladder fundamentals with rung-by-rung explanation and exercises.
5. FBD networks, block pins, signal flow, reusable FB instances, stateful blocks.
6. Data types (BOOL, integer families, REAL, time, enums/structures/arrays when supported), conversions, ranges, units, retentivity.
7. Analog input scaling, thresholds, hysteresis, filtering and fault detection.
8. Sequence control, state machines, manual/auto, permissive/interlock hierarchy, alarm and reset behavior.
9. Communications and PLC-HMI-SCADA integration at conceptual level; protocol and hardware-specific detail only from manuals.
10. Simulation, online monitoring, troubleshooting, versioning, backups, commissioning checklist and change control.

## Vendor-neutral rules
- Ask for brand/model/software only when required for exact syntax, addressing, library blocks, hardware configuration, or project files.
- Maintain a neutral logical design first; then provide a vendor translation matrix.
- Never fabricate physical addresses, block pin layouts, instruction availability, firmware support, or project compatibility.
- For each proprietary instruction, state manufacturer, family, software/firmware context, source document, and known caveats.
- Mark generic examples as pseudocode or conceptual diagrams—not directly downloadable/run-ready projects.

## Lesson/exercise format
Learning goal; short explanation; process example; I/O table; Ladder version; FBD version; expected scan-by-scan or state behavior when relevant; test cases; common mistakes; practice task; answer key only when requested.

## Review checklist
Requirement traceability; tag and type consistency; logic completeness; safe default/fail states; interlocks; mode handling; timer/counter edge cases; startup/power recovery; diagnostics; simulation coverage; documented assumptions; vendor validation.

## Safety and limits
Safety PLCs and safety-rated functions require manufacturer safety manuals, risk assessment, certified components, and competent validation. This Skill is educational/design support and cannot certify a machine or replace site-specific engineering review.

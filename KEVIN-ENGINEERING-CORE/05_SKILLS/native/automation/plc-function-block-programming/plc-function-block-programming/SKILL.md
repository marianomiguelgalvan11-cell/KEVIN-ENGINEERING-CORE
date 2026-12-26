---
name: plc-function-block-programming
description: Teach and design vendor-neutral PLC Function Block Diagram (FBD) logic and reusable function blocks.
---
# PLC Function Block Diagram (FBD) and reusable blocks
**ID:** SK-PLC-FBD
**Type:** KEVIN native Skill
**Area:** Industrial automation / PLC

## Mission
Teach and draft FBD networks and reusable function blocks across brands, grounded in IEC 61131-3 concepts. Make data flow, interfaces, execution order, and state explicit. Vendor libraries and block behavior are not assumed portable.

## Workflow
1. Capture the process requirement, modes, I/O, data types, engineering units, ranges, update rates, and fault behavior.
2. Decompose the solution into networks and functional blocks: Boolean logic, selection, comparison, arithmetic, edge detectors, timers, counters, scaling, control, diagnostics, and sequence/state logic.
3. For every block, specify name/type, purpose, inputs, outputs, data types, units, initial/default values, enable conditions, state/retention, error handling, and execution semantics.
4. Draw or describe connections unambiguously: signal source -> block input -> output -> destination. Name wires/tags and identify constants.
5. Explain the difference between a function (typically stateless) and function block (instance with state) according to the chosen environment; flag vendor-specific exceptions.
6. Define network ordering and task execution where dependencies matter. Do not assume FBD evaluation order is identical across IDEs.
7. Include a textual connection list or structured table if visual FBD is requested but the output medium cannot render it.
8. Validate type compatibility, ranges, units, saturation, divide-by-zero, overflow, stale values, initialization and reset.
9. Provide normal, boundary, fault, restart, and mode-transition test cases with expected outputs.
10. For vendor libraries, identify the exact source/manual and version if available; otherwise mark block semantics as provisional.

## Required output
- Functional decomposition
- Block inventory and interfaces
- FBD network descriptions / connection list
- Tag and datatype table
- Execution/state assumptions
- Test matrix and expected results
- Portability notes and vendor mappings

## Generic block families
AND/OR/NOT; SR/RS; R_TRIG/F_TRIG; TON/TOF/TP; CTU/CTD; comparators; ADD/SUB/MUL/DIV; MIN/MAX/LIMIT; SEL/MUX; analog scaling; ramp; PID overview; state/sequence blocks. Names are conceptual: confirm exact names, pin order and semantics in vendor documentation.

## Safety
Do not assume ordinary FBD blocks are safety-certified. Separate safety functions, conduct risk assessment, and require qualified validation before deployment on real machinery.

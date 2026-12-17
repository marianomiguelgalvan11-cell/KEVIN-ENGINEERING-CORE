#!/usr/bin/env python3
"""Validate key files, JSON registries, skill frontmatter, and agent presence."""
from pathlib import Path
import json, re, sys
ROOT = Path(__file__).resolve().parents[1]
errors=[]
required=["AGENTS.md","README.md","00_CORE/registries/skill_registry.json","00_CORE/registries/agent_registry.json","00_CORE/registries/agent_skill_routing.yaml","07_KNOWLEDGE_LIBRARY/rights/README.md"]
for rel in required:
    if not (ROOT/rel).is_file(): errors.append(f"Missing required file: {rel}")
for rel in ["00_CORE/registries/skill_registry.json","00_CORE/registries/agent_registry.json"]:
    try: json.loads((ROOT/rel).read_text(encoding="utf-8"))
    except Exception as e: errors.append(f"Invalid JSON {rel}: {e}")
for p in (ROOT/"05_SKILLS").rglob("SKILL.md"):
    txt=p.read_text(encoding="utf-8")
    if not txt.startswith("---"): errors.append(f"Missing frontmatter: {p.relative_to(ROOT)}")
    if not re.search(r"(?m)^name:\s*\S+", txt): errors.append(f"Missing name: {p.relative_to(ROOT)}")
    if not re.search(r"(?m)^description:\s*.+", txt): errors.append(f"Missing description: {p.relative_to(ROOT)}")
for p in (ROOT/"06_AGENTS").rglob("AGENT.md"):
    if len(p.read_text(encoding="utf-8").strip()) < 100: errors.append(f"Agent doc too short: {p.relative_to(ROOT)}")
if errors:
    print("\n".join("ERROR: "+e for e in errors)); sys.exit(1)
print("OK: repository checks passed")
print(f"Skills: {len(list((ROOT/'05_SKILLS').rglob('SKILL.md')))}")
print(f"Agents: {len(list((ROOT/'06_AGENTS').rglob('AGENT.md')))}")

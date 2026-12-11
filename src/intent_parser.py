"""Translate Acme's business-language intent.md into a structured requirements model.

This first version is deterministic and dependency-free. It extracts document structure
and applies transparent rules; it does not pretend to understand every policy nuance.
"""
from __future__ import annotations
import re
from pathlib import Path
from typing import Any


def _clean(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().strip("|").replace("**", "").replace("`", ""))


def _table_rows(lines: list[str]) -> list[list[str]]:
    rows = []
    for line in lines:
        if not line.strip().startswith("|"):
            continue
        cells = [_clean(c) for c in line.strip().strip("|").split("|")]
        if not cells or all(re.fullmatch(r"[-: ]+", c or "-") for c in cells):
            continue
        rows.append(cells)
    return rows


def parse_intent(intent_path: str | Path) -> dict[str, Any]:
    path = Path(intent_path)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    sections: dict[str, list[str]] = {}
    current = "document"
    sections[current] = []
    for line in lines:
        if line.startswith("## ") or line.startswith("### "):
            current = line.lstrip("# ").strip()
            sections.setdefault(current, [])
        sections[current].append(line)

    goals = []
    for line in sections.get("2. Business goals and desired outcomes", []):
        m = re.match(r"\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if m and "Business goal" not in line and not re.match(r"\|[- :|]+\|$", line):
            goals.append({"goal": _clean(m.group(1)), "why": _clean(m.group(2)), "desired_outcome": _clean(m.group(3))})

    personas = []
    for heading, body in sections.items():
        if re.match(r"3\.\d+(?:\.|\s)", heading):
            role = re.sub(r"^3\.\d+\s*", "", heading).strip(" .")
            responsibility = next((_clean(x.split(":",1)[1].strip("* ")) for x in body if x.startswith("**Responsibility:**")), "")
            questions = [_clean(x[2:]) for x in body if x.startswith("- ") and "?" in x]
            personas.append({"persona": role, "responsibility": responsibility, "business_questions": questions})

    workflows = []
    for heading, body in sections.items():
        if re.match(r"4\.\d+(?:\.|\s)", heading):
            tasks = []
            for line in body:
                m = re.match(r"\s*\d+\.\s+(.*)", line)
                if m: tasks.append(_clean(m.group(1)))
            workflows.append({"workflow": re.sub(r"^4\.\d+\s*", "", heading).strip(" ."), "tasks": tasks})

    artifacts = []
    for row in _table_rows(sections.get("5. Business artifacts Acme uses", [])):
        if len(row) >= 3 and row[0].lower() != "artifact":
            artifacts.append({"artifact": row[0], "description": row[1], "used_in": row[2]})

    constraints = []
    for heading, body in sections.items():
        if heading.startswith("6."):
            for line in body:
                if line.strip().startswith("- "):
                    constraints.append({"area": heading, "rule": _clean(line.strip()[2:]), "status": "candidate_requires_business_confirmation"})

    kpis = []
    for heading, body in sections.items():
        if heading.startswith("7."):
            for row in _table_rows(body):
                if len(row) >= 3 and row[0].lower() != "kpi":
                    kpis.append({"name": row[0], "business_meaning": row[1], "business_purpose": row[2], "kpi_id": re.sub(r"[^a-z0-9]+", "_", row[0].lower()).strip("_")})

    unresolved = []
    for row in _table_rows(sections.get("10. Business questions that must be resolved", [])):
        if len(row) >= 2 and row[0].lower() != "area":
            unresolved.append({"area": row[0], "question": row[1], "status": "requires_business_decision"})

    dashboards = []
    for heading, body in sections.items():
        if heading.startswith("9."):
            bullets = [_clean(x.strip()[2:]) for x in body if x.strip().startswith("- ")]
            dashboards.append({"section": heading, "user_needs": bullets})

    return {
        "document": {"source_file": path.name, "customer": "Acme Retail", "parser": "deterministic_rules_v1", "business_profile": "illustrative"},
        "business_goals": goals,
        "personas": personas,
        "workflows": workflows,
        "business_artifacts": artifacts,
        "candidate_constraints": constraints,
        "kpis": kpis,
        "dashboard_needs": dashboards,
        "unresolved_business_questions": unresolved,
        "extraction_stats": {
            "goals": len(goals), "personas": len(personas), "workflows": len(workflows),
            "artifacts": len(artifacts), "constraints": len(constraints), "kpis": len(kpis),
            "unresolved_questions": len(unresolved)
        },
        "limitations": [
            "Markdown extraction is structural and rule-based; it does not infer missing policy decisions.",
            "KPI formula, owner, target, denominator policy, and source lineage require explicit validation.",
            "Extracted artifacts and terms are business concepts, not confirmed physical source tables."
        ]
    }


if __name__ == "__main__":
    import json, argparse
    p = argparse.ArgumentParser(description="Parse Acme intent.md into structured business requirements")
    p.add_argument("--input", default="intent.md")
    p.add_argument("--output", default="business_requirements.json")
    args = p.parse_args()
    result = parse_intent(args.input)
    out = Path(args.output); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Parsed {result['extraction_stats']} -> {out}")

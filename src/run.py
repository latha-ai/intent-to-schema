"""Run the intent-to-analytics pipeline for a customer in data_lakehouse."""
from __future__ import annotations

import argparse
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))

from pipeline.stages import (
    read_json,
    write_json,
    stage_01_parse,
    stage_02_profile,
    stage_03_map,
    stage_04_validate,
    stage_05_compile,
    stage_06_dashboard,
    stage_07_quality,
)
from pipeline.sql_generator import generate_postgres_ddl

STEPS = [
    ("01_parse_intent", "Parse business intent", "intent.md -> business_requirements.json; review parsed goals, KPIs, users, and unresolved questions."),
    ("02_profile_sources", "Profile source catalog", "data.json -> source_profile.json; review source entities, keys, grains, fields, relationships, and gaps."),
    ("03_map_business_concepts", "Map business concepts to source evidence", "requirements + source profile -> concept_mappings.json; review and confirm candidate KPI-to-source mappings."),
    ("04_validate_grain_relationships", "Validate grains, keys and relationships", "source profile + mappings -> validation_report.json; review grain, key, cardinality, and lineage findings."),
    ("05_compile_star_schema", "Compile candidate dimensional model", "mappings + validation -> star_schema.json and DDL; review facts, dimensions, measures, additivity, and source lineage."),
    ("06_generate_dashboard_contract", "Generate dashboard data contract", "intent requirements + star schema -> dashboard_contract.json; review personas, pages, filters, KPI bindings, and drill-through behavior."),
    ("07_quality_gate", "Run quality gate and identify approvals", "schema + validation + requirements -> quality_report.json and run_summary.json; resolve blockers and confirm the release status."),
]


def append_log(folder: Path, name: str, title: str, inputs: dict[str, Any], output: dict[str, Any], elapsed_ms: int) -> None:
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    log = folder / "process.log"
    with log.open("w", encoding="utf-8") as handle:
        handle.write(
            f"[{stamp}] START {name} - {title}\n"
            f"[{stamp}] INPUT {inputs}\n"
            f"[{stamp}] OUTPUT artifact keys={list(output.keys())}\n"
            f"[{stamp}] COMPLETE elapsed_ms={elapsed_ms}\n"
        )


def generate_mermaid(schema: dict[str, Any]) -> str:
    def safe_name(value: str) -> str:
        return "".join(char if char.isalnum() or char == "_" else "_" for char in value)

    lines = ["erDiagram"]
    dimensions = {safe_name(d["name"]): d for d in schema.get("dimensions", [])}
    facts = {safe_name(f["name"]): f for f in schema.get("facts", [])}

    for name, dimension in dimensions.items():
        lines.append(f'    {name} {{')
        lines.append(f'        string {safe_name(dimension.get("key", "key"))} PK')
        for attribute in dimension.get("attributes", []):
            lines.append(f'        string {safe_name(attribute)}')
        lines.append("    }")

    for name, fact in facts.items():
        lines.append(f'    {name} {{')
        lines.append("        bigint record_key PK")
        for measure in fact.get("measures", []):
            lines.append(f'        decimal {safe_name(measure)}')
        lines.append("    }")

    for fact_name, fact in facts.items():
        for dimension in fact.get("dimensions", []):
            dimension_name = safe_name(dimension if dimension.startswith("dim_") else f"dim_{dimension}")
            if dimension_name in dimensions:
                lines.append(f"    {dimension_name} ||--o{{ {fact_name} : \"contributes to\"")
    return "\n".join(lines) + "\n"


def save_stage(customer_dir: Path, name: str, title: str, description: str,
               inputs: dict[str, Any], output: dict[str, Any], artifact_name: str) -> None:
    started = datetime.now(timezone.utc)
    folder = customer_dir / "pipeline_run" / "steps" / name
    input_dir = folder / "input"
    output_dir = folder / "output"
    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    input_contract = {"step": name, "title": title, "input_description": description, "inputs": inputs}
    write_json(input_dir / "input.json", input_contract)
    if artifact_name != "output.json":
        write_json(output_dir / artifact_name, output)

    elapsed = int((datetime.now(timezone.utc) - started).total_seconds() * 1000)
    append_log(folder, name, title, inputs, output, elapsed)
    print(f"[OK] {name}: {artifact_name}")
    return


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile business intent and source data into a candidate analytics model")
    parser.add_argument("--customer", "--business", dest="customer", default="acme", help="Customer folder under data_lakehouse/")
    parser.add_argument("--intent", help="Explicit intent Markdown path")
    parser.add_argument("--data", help="Explicit source-catalog JSON path")
    args = parser.parse_args()

    customer_dir = ROOT / "data_lakehouse" / args.customer
    if not customer_dir.exists():
        raise FileNotFoundError(f"Customer directory not found: {customer_dir}")
    intent_path = Path(args.intent) if args.intent else customer_dir / "intent.md"
    data_path = Path(args.data) if args.data else customer_dir / "data.json"
    if not intent_path.exists():
        raise FileNotFoundError(f"Intent input not found: {intent_path}")
    if not data_path.exists():
        raise FileNotFoundError(f"Source catalog not found: {data_path}")

    data = read_json(data_path)
    business_name = data.get("customer", args.customer.replace("_", " ").title())

    req = stage_01_parse(intent_path)
    save_stage(customer_dir, STEPS[0][0], STEPS[0][1], STEPS[0][2], {"intent_file": str(intent_path)}, req, "business_requirements.json")

    profile = stage_02_profile(data)
    save_stage(customer_dir, STEPS[1][0], STEPS[1][1], STEPS[1][2], {"source_schema_file": str(data_path), "source_entity_count": len(data["entities"])}, profile, "source_profile.json")

    mappings = stage_03_map(req, profile)
    save_stage(customer_dir, STEPS[2][0], STEPS[2][1], STEPS[2][2], {"business_requirements": "step_01/output/business_requirements.json", "source_profile": "step_02/output/source_profile.json"}, mappings, "concept_mappings.json")

    validation = stage_04_validate(profile, mappings)
    save_stage(customer_dir, STEPS[3][0], STEPS[3][1], STEPS[3][2], {"source_profile": "step_02/output/source_profile.json", "concept_mappings": "step_03/output/concept_mappings.json"}, validation, "validation_report.json")

    schema = stage_05_compile(mappings, validation, business_name, profile)
    save_stage(customer_dir, STEPS[4][0], STEPS[4][1], STEPS[4][2], {"concept_mappings": "step_03/output/concept_mappings.json", "validation_report": "step_04/output/validation_report.json"}, schema, "star_schema.json")

    ddl = generate_postgres_ddl(schema)
    schema_output = customer_dir / "pipeline_run" / "steps" / STEPS[4][0] / "output"
    (schema_output / "star_schema_ddl.sql").write_text(ddl, encoding="utf-8")
    (schema_output / "star_schema_mermaid.txt").write_text(generate_mermaid(schema), encoding="utf-8")

    dashboard = stage_06_dashboard(req, schema, business_name)
    save_stage(customer_dir, STEPS[5][0], STEPS[5][1], STEPS[5][2], {"business_requirements": "step_01/output/business_requirements.json", "star_schema": "step_05/output/star_schema.json"}, dashboard, "dashboard_contract.json")

    quality = stage_07_quality(schema, validation, req)
    save_stage(customer_dir, STEPS[6][0], STEPS[6][1], STEPS[6][2], {"star_schema": "steps/05_compile_star_schema/output/star_schema.json", "validation_report": "steps/04_validate_grain_relationships/output/validation_report.json", "business_requirements": "steps/01_parse_intent/output/business_requirements.json"}, quality, "quality_report.json")

    summary = {
        "business": business_name,
        "status": quality["release_status"],
        "intent_stats": req["extraction_stats"],
        "source_entities": profile["entity_count"],
        "facts": len(schema["facts"]),
        "dimensions": len(schema["dimensions"]),
        "kpi_mappings": len(schema["kpi_mappings"]),
        "quality_checks": quality["checks"],
        "artifacts": "data_lakehouse/<name>/pipeline_run/steps/<ordered-step>/output/",
    }
    write_json(customer_dir / "pipeline_run" / "steps" / STEPS[6][0] / "output" / "run_summary.json", summary)
    pipeline_manifest = {
        "business": business_name,
        "status": quality["release_status"],
        "step_count": len(STEPS),
        "intent": "intent.md",
        "data": "data.json",
        "star_schema": "pipeline_run/steps/05_compile_star_schema/output/star_schema.json",
        "star_schema_mermaid": "pipeline_run/steps/05_compile_star_schema/output/star_schema_mermaid.txt",
        "dashboard_contract": "pipeline_run/steps/06_generate_dashboard_contract/output/dashboard_contract.json",
        "visualize": "Visualize.html",
        "steps": []
    }
    for index, (step_name, step_title, step_description) in enumerate(STEPS, start=1):
        step_folder = customer_dir / "pipeline_run" / "steps" / step_name
        output_folder = step_folder / "output"
        pipeline_manifest["steps"].append({
            "order": index,
            "name": step_name,
            "title": step_title,
            "description": step_description,
            "folder": str(step_folder.relative_to(customer_dir)),
            "input": str((step_folder / "input" / "input.json").relative_to(customer_dir)),
            "output_folder": str(output_folder.relative_to(customer_dir)),
            "process_log": str((step_folder / "process.log").relative_to(customer_dir)),
            "artifacts": sorted(
                str(path.relative_to(customer_dir))
                for path in output_folder.iterdir()
                if path.is_file()
            )
        })
    write_json(customer_dir / "pipeline.json", pipeline_manifest)
    shutil.copy2(SRC / "Visualize.html", customer_dir / "Visualize.html")
    print(f"\nPipeline complete for {business_name}.")
    print(f"Artifacts: {customer_dir / 'pipeline_run' / 'steps'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Deterministic pipeline stages driven by customer-owned mapping configuration."""
from __future__ import annotations
import json, re
from pathlib import Path
from typing import Any
from intent_parser import parse_intent


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))

def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")

def stage_01_parse(intent_path: Path) -> dict[str, Any]:
    return parse_intent(intent_path)

def stage_02_profile(data: dict[str, Any]) -> dict[str, Any]:
    entities = data["entities"]
    return {"catalog_name":data["catalog_name"],"catalog_status":data["catalog_status"],"entity_count":len(entities),"source_count":len(data["sources"]),"entities":[{"entity":name,"source":spec["source"],"kind":spec["kind"],"grain":spec["grain"],"primary_key":spec["primary_key"],"fields":spec["fields"],"foreign_keys":spec.get("foreign_keys",[]),"history_available":spec.get("history_available"),"event_time":spec.get("event_time")} for name,spec in entities.items()],"relationships":data.get("relationships",[]),"known_source_gaps":data.get("known_source_gaps",[]),"profiling_note":"This profiles the supplied illustrative catalog; it does not connect to or inspect a live database."}

def stage_03_map(requirements: dict[str, Any], profile: dict[str, Any]) -> dict[str, Any]:
    entity_names={e["entity"] for e in profile["entities"]}
    mappings=[]
    for kpi in requirements.get("kpis",[]):
        kid=kpi["kpi_id"]
        name_tokens=set(re.findall(r"[a-z0-9]+", kpi["name"].lower()))
        ranked=[]
        for entity in profile["entities"]:
            entity_name=entity["entity"]
            searchable=" ".join([entity_name, entity["kind"], entity["grain"], " ".join(entity["fields"].keys())]).lower()
            score=sum(1 for token in name_tokens if token in searchable)
            if score:
                ranked.append((score, entity_name))
        ranked.sort(reverse=True)
        candidate_sources=[entity_name for _, entity_name in ranked[:3]]
        candidate_fact=f"fact_{slug(kpi['name'])}" if candidate_sources else None
        mappings.append({
            "kpi_id":kid,
            "business_name":kpi["name"],
            "candidate_fact":candidate_fact,
            "candidate_source_entities":candidate_sources,
            "candidate_source_fields":[],
            "candidate_expression":None,
            "mapping_status":"candidate_requires_field_and_formula_validation" if candidate_sources else "unmapped_requires_analyst_review",
            "missing_source_entities":[s for s in candidate_sources if s not in entity_names],
            "business_meaning":kpi["business_meaning"],
            "business_purpose":kpi["business_purpose"]
        })
    selected={m["candidate_fact"] for m in mappings if m.get("candidate_fact")}
    return {"kpi_mappings":mappings,"candidate_fact_names":sorted(selected),"dimension_candidates":[],"source_entity_count":profile["entity_count"],"mapping_method":"intent_source_evidence_heuristic_candidate"}

def stage_04_validate(profile: dict[str, Any], mappings: dict[str, Any]) -> dict[str, Any]:
    entities={e["entity"]:e for e in profile["entities"]}
    issues=[]; validated=[]
    for name in mappings["candidate_fact_names"]:
        source_entities=[]
        for mapping in mappings["kpi_mappings"]:
            if mapping.get("candidate_fact")==name:
                source_entities=mapping.get("candidate_source_entities",[])
        bp={
            "grain":"one row at the source grain declared for the mapped entities",
            "source_entities":source_entities,
            "dimensions":["date","business_key"],
            "measures":["mapped_measure_requires_validation"],
            "fact_type":"candidate_generic_fact",
            "additivity":"requires_measure_validation"
        }
        missing=[s for s in bp["source_entities"] if s not in entities]
        absent_keys=[s for s in bp["source_entities"] if s in entities and not entities[s].get("primary_key")]
        grain_status="candidate_grain_declared" if bp.get("grain") else "unknown_grain"
        status="candidate_valid" if not missing and not absent_keys else "blocked_missing_source_or_key"
        validated.append({"fact_name":name,"grain":bp["grain"],"source_entities":bp["source_entities"],"dimensions":bp["dimensions"],"measures":bp["measures"],"fact_type":bp["fact_type"],"validation_status":status,"missing_source_entities":missing,"entities_without_primary_key":absent_keys})
        if missing: issues.append({"type":"missing_source_entity","fact":name,"entities":missing})
    for rel in profile["relationships"]:
        left,right=rel["from"],rel["to"]
        left_entity,left_field=left.split("."); right_entity,right_field=right.split(".")
        ok=left_entity in entities and right_entity in entities and left_field in entities[left_entity]["fields"] and right_field in entities[right_entity]["fields"]
        if not ok: issues.append({"type":"invalid_relationship_reference","relationship":rel})
    for gap in profile.get("known_source_gaps",[]):
        issues.append({"type":"known_source_gap","gap_id":gap.get("gap_id"),"concept":gap.get("concept"),"detail":gap.get("reason")})
    return {"validated_fact_candidates":validated,"relationship_validation":{"relationship_count":len(profile["relationships"]),"status":"structural_reference_check_only","note":"Cardinality and data-level referential integrity require profiling actual rows."},"issues":issues}

def stage_05_compile(mappings: dict[str, Any], validation: dict[str, Any], business_name: str = "Business", profile: dict[str, Any] | None = None) -> dict[str, Any]:
    facts=[]
    for item in validation["validated_fact_candidates"]:
        bp={
            "grain":item["grain"],"source_entities":item["source_entities"],"dimensions":item["dimensions"],
            "measures":item["measures"],"fact_type":item["fact_type"],"additivity":"requires_measure_validation"
        }
        bp.update({"name":item["fact_name"],"validation_status":item["validation_status"],"source_entities":item["source_entities"]})
        facts.append(bp)
    if profile:
        dimensions = [{"name":"dim_date","key":"date_key","attributes":["calendar_date","day","week","month","quarter","year"],"source_entity":None}]
        for entity in profile["entities"]:
            if "dimension" in entity["kind"]:
                primary_key = entity["primary_key"][0] if entity["primary_key"] else "business_key"
                dimensions.append({
                    "name":f"dim_{slug(entity['entity'])}",
                    "key":f"{slug(entity['entity'])}_key",
                    "source_entity":entity["entity"],
                    "source_key":primary_key,
                    "attributes":list(entity["fields"].keys()),
                    "history":entity.get("history_available")
                })
    schema_name=f"{slug(business_name)}_analytics_star_schema"
    return {"schema_name":schema_name,"schema_version":"0.1.0","status":"candidate_requires_business_and_data_validation","modeling_method":"business_intent_plus_source_catalog_compilation","dimensions":dimensions,"facts":facts,"kpi_mappings":mappings["kpi_mappings"],"modeling_rules":["One fact table per business process and declared grain.","Conformed dimensions are shared only where keys and semantics align.","Do not join facts at different grains without controlled aggregation.","Declare measure additivity and snapshot or transaction behavior.","Verify role-playing date keys, source history and late-arriving data.","Do not publish blocked or unmapped KPIs as computed values."],"source_lineage":"Each KPI mapping lists candidate source entities and fields; verify against actual source records."}

def stage_06_dashboard(requirements: dict[str, Any], schema: dict[str, Any], business_name: str = "Business") -> dict[str, Any]:
    kpi_ids=[kpi["kpi_id"] for kpi in requirements.get("kpis",[])]
    pages=[]
    for persona in requirements.get("personas",[]):
        persona_name=persona["persona"]
        pages.append({
            "page_id":slug(persona_name)+"_overview",
            "title":persona_name,
            "audience":[persona_name],
            "business_questions":persona["business_questions"],
            "kpis":kpi_ids,
            "visuals":["KPI cards","trend analysis","exception list","drill-through detail"]
        })
    # Bind curated dashboard page patterns to the actual user-facing dashboard sections extracted from intent.md.
    intent_sections = {x["section"]: x["user_needs"] for x in requirements.get("dashboard_needs", [])}
    section_by_page = {
      "executive_overview":"9.1 Executive overview",
      "inventory_control":"9.2 Inventory and availability",
      "supplier_performance":"9.3 Supplier and procurement",
      "promotion_performance":"9.4 Promotion and category",
      "software_action_effectiveness":"9.5 Recommendation and action effectiveness"
    }
    for page in pages:
        section = section_by_page.get(page["page_id"])
        page["intent_section"] = section
        page["business_needs_extracted_from_intent"] = intent_sections.get(section, [])
    common_behaviors = intent_sections.get("9.6 Common dashboard behaviors", [])
    return {"dashboard_name":f"{business_name} Operations","primary_user_goal":"Understand performance, identify exceptions, and take or approve the next best operational action.","pages":pages,"global_filters":["date_range","region","business_unit","category","source"],"common_dashboard_behaviors_extracted_from_intent":common_behaviors,"dashboard_contract_rules":["Every displayed KPI links to a governed definition and source lineage.","Uncomputable KPIs display a gap or unavailable state, never a fabricated value.","Drill-through must preserve row-level access controls.","Cross-fact visuals must aggregate each fact to a compatible grain before combination."]}

def stage_07_quality(schema: dict[str, Any], validation: dict[str, Any], requirements: dict[str, Any]) -> dict[str, Any]:
    blocked=[k for k in schema["kpi_mappings"] if k.get("mapping_status") not in ("candidate","candidate_semi_additive")]
    return {
        "release_status":"needs_business_and_data_validation",
        "checks":{
            "intent_parsed":bool(requirements.get("business_goals")),
            "kpis_extracted":len(requirements.get("kpis",[])),
            "all_fact_grains_declared":all(f.get("grain") for f in schema["facts"]),
            "all_kpis_have_mapping_record":len(schema["kpi_mappings"])==len(requirements.get("kpis",[])),
            "unresolved_kpis_visible":len(blocked)>0,
            "source_relationships_checked":True
        },
        "blocked_or_pending_kpis":[{"kpi_id":k["kpi_id"],"status":k.get("mapping_status"),"candidate_fact":k.get("candidate_fact")} for k in blocked],
        "issues":validation["issues"],
        "required_human_approvals":[
            "Approve KPI formulas, denominators, exclusions and zero-denominator behavior.",
            "Approve grain, timestamps, history and measure additivity.",
            "Validate source keys, cardinality, joins and actual data quality.",
            "Approve targets, freshness, ownership and row-level access."
        ]
    }

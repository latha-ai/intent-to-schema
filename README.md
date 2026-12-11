# Intent-to-Schema

## Main design principle: requirements as executable specifications

The defining design principle is **requirements as spec**.

`intent.md` is not documentation for humans to translate manually after the
pipeline is complete. It is a versioned, machine-readable intent specification
that drives the context engine:

```text
intent specification + source contract
        ↓
structured requirements
        ↓
semantic and source mappings
        ↓
candidate data model
        ↓
deterministic validation
        ↓
dashboard contract
        ↓
human approval
```

The pipeline interprets explicit requirements for goals, KPIs, users, dashboards,
workflows, constraints, policies, and unresolved decisions. The source contract
provides the available entities, keys, grains, fields, relationships, and quality
constraints. Pipeline stages generate traceable artifacts from those inputs rather
than embedding customer requirements in Python code.

This enables a governed implementation loop:

1. Define or update the customer requirements in `intent.md`.
2. Profile the source contract in `data.json`.
3. Generate candidate requirements and mappings.
4. Validate structural and business rules.
5. Require human confirmation for ambiguous or policy-sensitive decisions.
6. Compile and publish the approved model and dashboard contract.
7. Re-run the same pipeline when the spec or source contract changes.

This creates a bidirectional link between requirements and implementation:
requirements specify the expected intent and artifacts, while generated outputs
provide evidence of what the pipeline interpreted, mapped, validated, and left
for approval.

The reusable Python pipeline is in [src/](/Users/ssamala/LSWork/intent-to-schema/src).
Each customer owns its intent, source catalog, and generated pipeline artifacts
under [data_lakehouse/](/Users/ssamala/LSWork/intent-to-schema/data_lakehouse).

```text
src/
  run.py
  intent_parser.py
  pipeline/
  Visualize.html

data_lakehouse/
  <customer>/
    intent.md
    data.json
    pipeline.json
    Visualize.html
    pipeline_run/
      steps/
```

[acme/Visualize.html](./data_lakehouse/acme/Visualize.html)
[northstar/Visualize.html](./data_lakehouse/northstar/Visualize.html)

## Primary inputs

| Input | Required | Purpose |
|---|---|---|
| `intent.md` | Yes | Describes the customer's goals, KPIs, users, workflows, dashboard needs, business policies, constraints, and unresolved questions. It does not require SQL or a physical star schema. |
| `data.json` | Yes | Describes the available source systems, entities, keys, fields, grains, relationships, history, timestamps, and known source gaps. It may represent a source catalog or generated source metadata. |

The pipeline compares the user's requested dashboard and business intent in
`intent.md` against the source evidence in `data.json`. It proposes candidate
mappings and analytical structures; it does not treat unverified candidates as
approved production definitions.

## Run a customer pipeline

```bash
python3 src/run.py --customer acme
python3 src/run.py --customer northstar
```

For a new customer:

```bash
python3 src/run.py --customer <name> \
  --intent /path/to/intent.md \
  --data /path/to/data.json
```

## Pipeline steps and inputs

| Step name, inputs, and outputs | What it does automatically | Review and confirmation |
|---|---|---|
| **`01_parse_intent`**<br>**Inputs:** `intent.md`<br>**Outputs:** `business_requirements.json` | Extracts Markdown sections, business goals, personas, workflows, artifacts, constraints, KPIs, dashboard needs, and unresolved questions into structured requirements. | Review extracted goals, personas, KPIs, dashboard needs, constraints, and unresolved questions. |
| **`02_profile_sources`**<br>**Inputs:** `data.json`<br>**Outputs:** `source_profile.json` | Profiles the declared source catalog: counts entities and sources, records keys, fields, grains, relationships, history availability, event time, and known source gaps. | Review entities, primary keys, fields, grains, relationships, history, and source gaps. |
| **`03_map_business_concepts`**<br>**Inputs:** `business_requirements.json`, `source_profile.json`<br>**Outputs:** `concept_mappings.json` | Scores KPI names and source evidence to propose candidate source entities and fields. It produces candidate fact names, mappings, and unresolved or unmapped statuses; it does not approve a mapping. | Confirm that each KPI maps to the intended source entities and fields. Approve or reject candidates and formulas. |
| **`04_validate_grain_relationships`**<br>**Inputs:** `source_profile.json`, `concept_mappings.json`<br>**Outputs:** `validation_report.json` | Declares candidate fact grains and checks primary-key coverage, source entity existence, relationship references, and known source gaps. It performs structural validation only; it does not query live data. | Confirm fact grains, key coverage, relationship cardinality, referential integrity, and source coverage. |
| **`05_compile_star_schema`**<br>**Inputs:** concept mappings, validation report<br>**Outputs:** `star_schema.json`, `star_schema_ddl.sql`, `star_schema_mermaid.txt` | Builds candidate fact and dimension structures, preserves validation status and source lineage, and generates a Mermaid diagram and PostgreSQL DDL skeleton. | Review facts, dimensions, measures, additivity, source lineage, and policy-dependent calculations before deployment or publishing. |
| **`06_generate_dashboard_contract`**<br>**Inputs:** parsed intent, compiled star schema<br>**Outputs:** `dashboard_contract.json` | Creates dashboard pages and personas from the extracted requirements, binds available KPI mappings, and defines filters, visuals, and dashboard rules. | Review audience personas, pages, filters, KPI bindings, visuals, drill-through behavior, and access controls. |
| **`07_quality_gate`**<br>**Inputs:** star schema, validation report, parsed requirements<br>**Outputs:** `quality_report.json`, `run_summary.json` | Checks whether intent was parsed, KPIs have mappings, grains are declared, and blocked or unresolved mappings remain visible. It produces a release status and approval checklist. | Resolve blockers and obtain business and data-owner approval. Do not publish blocked KPIs as computed values. |

## Context engine

The pipeline can be described as a **context engine**: it combines customer intent,
approved semantic knowledge, source metadata, deterministic validation, AI
proposals, and human decisions into a traceable analytical model.

An ontology is a key context source, not the complete context engine. It provides
a governed semantic bridge between business intent and physical source data.

| Hypothetical ontology step | Input | What AI does | What the user confirms |
|---|---|---|---|
| Discover ontology concepts | `intent.md` and the approved business ontology | Extracts business concepts, synonyms, KPI names, definitions, identifiers, and relationships. | Confirm the meaning of ambiguous concepts and select the governing KPI definition. |
| Resolve semantic entities | Parsed intent, ontology, and `data.json` | Matches business concepts to source entities and fields, while reporting confidence, aliases, and alternative candidates. | Confirm or reject entity matches and identify the authoritative source. |
| Validate metric semantics | KPI definition, ontology formulas, source fields, and metric policies | Proposes formula lineage, filters, currency and time handling, measure additivity, and policy dependencies. | Approve calculations, denominators, exclusions, return treatment, cost timing, and reporting periods. |
| Propose fact and dimension grain | Source profiles, ontology relationships, and candidate mappings | Recommends candidate facts, dimensions, surrogate keys, role-playing dimensions, bridge tables, and fact or snapshot grain. | Confirm the declared grain and relationships that the physical model must use. |
| Propose schema | Approved semantics and structural validation | Generates the star schema, DDL, Mermaid diagram, dashboard bindings, and unresolved decision list. | Confirm facts, dimensions, measures, keys, filters, and dashboard KPIs before publishing. |
| Generate mapping feedback | User decisions and the proposed mapping set | Updates future proposals, preserves alternatives, and creates a review report explaining accepted and rejected mappings. | Review changes, provide rejection reasons, and record final ownership and approval status. |

### Proposed automated workflow

1. Parse `intent.md` and index the approved ontology.
2. Use AI to match user goals and KPIs to governed ontology concepts.
3. Use AI to match ontology concepts to entities and fields in `data.json`.
4. Run deterministic checks for missing keys, invalid relationships, grain
   incompatibility, and source gaps.
5. Produce candidate mappings and a candidate star schema.
6. Present the proposal to the business metric owner and data architect for
   confirmation.
7. Store accepted decisions as a versioned customer approval record.
8. Re-run the pipeline with the confirmed mappings and generate the final
   dashboard contract.

AI should produce recommendations and evidence, not silently approve an ontology
match or publish a KPI. A user confirmation gate is required before the pipeline
promotes a candidate artifact into a release candidate.

The confirmation record should include accepted mappings, rejected alternatives,
approvers, timestamps, formula decisions, policy decisions, source lineage, and
the `intent.md` and `data.json` versions used for the review.

Each step writes its inputs, outputs, and process log under:

```text
data_lakehouse/<customer>/pipeline_run/steps/<ordered-step>/
```

The pipeline exists to trace and validate that journey:

```text
user intent -> candidate meaning -> source evidence -> candidate mappings
-> grain and relationship validation -> candidate schema -> dashboard contract
-> human approval and quality gate
```

It separates AI or heuristic candidates from deterministic validation and
publishing decisions. Any generated candidate that affects a metric definition,
business grain, source mapping, or dashboard result should be reviewed before it
is approved for production use.

## Production Context Engine Architecture

```
Business Intent
      +
Approved Ontology / Glossary
      +
Source Metadata and Data Contracts
      +
Data Catalog and Lineage
      ↓
AI Proposal Engine
      ↓
Deterministic Validation
      ↓
Human Approval Workflow
      ↓
Versioned Semantic Model
      ↓
Warehouse Deployment
      ↓
Dashboard Contract and KPI Publication
```
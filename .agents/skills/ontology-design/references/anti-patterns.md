# Ontology design: Anti-patterns

Source: https://www.palantir.com/docs/foundry/ontology/ontology-anti-patterns/  
Offline dump: [../sources/ontology-anti-patterns.md](sources/ontology-anti-patterns.md)

Neighbors: [Structural guidance](https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/) → this page → [Semantic search overview](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search/)

Golden Hammer naming reference: [Law of the instrument](https://en.wikipedia.org/wiki/Law_of_the_instrument) (offline: [../sources/law-of-the-instrument-wikipedia.md](sources/law-of-the-instrument-wikipedia.md))

## Master table

| Anti-pattern | Description | Solution |
| --- | --- | --- |
| System Silos | Separate object types per source system | Merge in pipelines; unified object types |
| Kitchen Sink | Unnecessary technical columns as properties | Curate; exclude ETL metadata |
| Department Silos | Each department owns its version of shared entities | Shared types; props/links for dept-specific data |
| God Object | One type represents multiple distinct entities | Distinct types; interfaces for shared traits |
| Golden Hammer | One tool for every problem | Match tool to job |
| Action Sprawl | Many single-property actions | Cohesive business-operation actions |
| Time Machine | Historical versions as separate objects/types | One object + history/amendments/time series |
| Misnomer | Vague/misleading names | Specific descriptive names; qualify props; name links by relationship |

---

## System Silos

Separate types for the same real-world entity based on source system.

**Causes:** independent system owners; uncertainty merging; preserve system-specific fields without deciding essentials.

**Example:** `HR System Employee`, `Badge System Employee`, `Project Management Employee` instead of `Employee`.

**Problems:** fragmented view; duplicated actions/links/apps; inconsistent data; N-way maintenance.

**Fix**

1. Cross-system primary key.
2. Transform joining sources.
3. Precedence rules for conflicts (e.g. HR authoritative for title).
4. One object type on the merged dataset.

---

## Kitchen Sink

Object types include irrelevant technical columns from external systems.

**Causes:** “just in case”; unclear meaning; direct source mapping; fear of losing data.

**Exclude examples:** `_crm_extracted_at`, `_crm_sequence`, `last_etl_update_timestamp`.

**Problems:** user confusion; scale/index cost; buried insights.

**Include vs exclude**

| Include | Exclude |
| --- | --- |
| Business IDs | Pipeline metadata |
| Human-readable attributes | Internal system IDs with no business meaning |
| Business-process dates | Data-engineering-only timestamps |
| Status needed for filter/action | Pipeline audit/debug columns |

**Fix:** ask “Would someone see, search, or filter by this?”; keep tech metadata in backing dataset; hide borderline props; document why each property exists.

---

## Department Silos

Departments create their own versions of the same entity; Ontology mirrors org chart.

**Example:** Sales/Support/Billing/Marketing each create a customer type.

**Problems:** no single source of truth; blocked cross-functional workflows; duplicated development; governance nightmare.

**Fix**

1. Identify cross-boundary entities.
2. Cross-functional working group for shared types.
3. Dept attributes as properties on the shared object.
4. Links to dept-specific objects (`Customer` → `Support Ticket`).
5. Different “views” via object views / apps / restricted views — not duplicated types.
6. Restricted views when property access must be team-scoped.

---

## God Object

One type overloaded to represent many distinct entities (often “Asset” with 150+ mostly-null properties).

**Indicators:** many nulls; property meaning depends on category; “what kind of X is this?”; heavy conditional validation.

**Problems:** semantic confusion; sparse data; impossible validation; poor search; complex actions.

**Fix:** distinct types per entity; interfaces only for genuinely shared properties/behaviors; migrate instances.

---

## Golden Hammer

Over-reliance on one familiar tool (actions, pipelines, or functions) for every problem.

**Examples of misuse**

- Action “Calculate Regional Sales Totals” instead of daily pipeline aggregation
- Pipeline that assigns on-call and notifies instead of automation on new Alert
- Function-backed `fullName = first + last` instead of pipeline concat
- Batch poll every minute instead of automation or streaming

**Tool map**

| Tool | Best for | Not ideal for |
| --- | --- | --- |
| Action types | Human decisions; user-initiated edits on few objects; immediate input-driven changes | Batch calc; scheduled updates; no-human event reactions |
| Pipelines (batch) | Aggregations, cleansing, enrichment, pre-compute on schedule/arrival | Real-time reactions to individual object changes; human input |
| Pipelines (streaming) | Continuous low-latency enrichment/status | Infrequent updates; human input; Ontology-level event reaction |
| Automations | Event-driven reactions to Ontology changes; notify/orchestrate without user | Heavy processing; complex multi-dataset joins; human judgment |
| Functions | Complex live multi-object compute/validation that cannot be pre-computed | Simple pipeline-derivable values; large batch |
| Schedules | Recurring builds / time orchestration | Real-time individual object reactions |

**Heuristics**

1. No human judgment/input? → pipeline or automation, not action.
2. Data transform vs operational workflow? → pipeline vs automation.
3. Can pre-compute from source columns? → pipeline, not function.
4. Polling every N minutes? → automation (or streaming for continuous source data).
5. Need continuous freshness? → streaming over aggressive batch.

---

## Action Sprawl

Many narrow `Set/Update [Property]` actions instead of cohesive business operations.

**Indicators:** >10 actions per type; always-sequential actions; names like `Set X`; users complain about steps.

**Problems:** overwhelming UX; fragmented workflows; no business mapping; fragmented audit trails.

**Fix:** map real processes; bundle related fields; optional params inside one action; name after the operation (`Transfer Employee`, `Approve Purchase Order`); enforce constraints in action rules/validation.

---

## Time Machine

Historical versions modeled as separate objects or object types (`Contract v1/v2`, `Contract 2023/2024` types).

**Indicators:** version/revision/isCurrent flags; object count grows with changes; confusion which object to link.

**Problems:** object explosion; ambiguous current state; ambiguous links; brittle reporting.

**Fix**

1. One object per real-world entity for current state.
2. Linked history/amendment type for changes.
3. Time series properties for frequently changing values.
4. Backing dataset / edits history for full audit when needed.

---

## Misnomer

Vague, generic, or misleading names for types, properties, and links.

**Indicators:** constant “what does this mean?”; one name fits many concepts; bare `value`/`type`/`date`/`name`; links named “related to”.

**Problems:** misinterpretation; steep learning curve; docs become mandatory and stale; cross-team drift.

**Fix:** naming conventions + governance; specific nouns; qualify props (`monetaryValue`, `quantityOnHand`); relationship-named links; descriptions + valid values; validate names with end users.

---

## Closing note (official)

Focus on modeling reality, intentional curation, cross-team collaboration, and right-tool kinetics. Design is iterative — when stuck, re-check whether an anti-pattern is emerging before the model hardens.

<!-- source: https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/ -->

# Ontology design: Best practices

Source: https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/  
Offline dump: [../sources/ontology-best-practices.md](../sources/ontology-best-practices.md)

Neighbors: [Interfaces / Metadata reference](https://www.palantir.com/docs/foundry/interfaces/interface-metadata/) → this page → [Structural guidance](https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/)

## Design guidelines (checklist)

1. **Model reality, not systems** — object types = real-world entities, not source/department shapes. Principle: domain-driven design.
2. **Curate intentionally** — every property has clear business or technical value. See structural: normalization and derived properties.
3. **Collaborate across teams** — siloed teams cause duplication. Principle: don't repeat yourself.
4. **Keep object types focused** — one type = one distinct entity. Principle: domain-driven design.
5. **Choose the right tool** — actions for human/agent decisions; pipelines for automated transforms. Anti-pattern: Golden Hammer.
6. **Use interfaces for abstraction** — shared characteristics via interfaces, not wide sparse types. Principle: composition over deep hierarchies.
7. **Document your decisions** — object types, properties, and links (Ontology Manager / equivalent).

## Core design principles (priority order)

| Priority | Principle | Core idea |
| --- | --- | --- |
| 1 | Domain-driven design | Model the real world, not the source data. |
| 2 | Don't repeat yourself | If you built the same thing three times, refactor. |
| 3 | Open for extension, closed for modification | Protect core models; enable builders to extend them. |
| 4 | Composition over deep hierarchies | Multiple inheritance via interfaces; keep things pluggable. |

Practical constraints always matter — see Pragmatism below.

### 1. Domain-driven design

The Ontology models the real world, not the source data.

Objects = semantically meaningful concepts (`Patient`, `WorkOrder`, `Vessel`), not tables/API responses/spreadsheet tabs. Links = real relationships, not join-key artifacts.

Resist 1:1 column→property “ontologize a dataset” completion. That is the Kitchen Sink path. A good Ontology feels intuitive for humans and agents because it matches how the domain is already thought about.

**Anti-patterns**

- Object types mirror source tables
- Properties mapped 1:1 without curation
- Source naming (`dtLastInspMod`) instead of business language (`lastInspectionDate`)
- Model designed from data rather than domain understanding
- One source row with multiple entities → one object type

**Example**

CSV `order_id, customer_name, customer_email, product_sku, quantity` → prefer `Order` + `Customer` + `Product` with links, not one `OrderData` type.

**Impact**

| Problem | Impact |
| --- | --- |
| Unintuitive model | Users/agents cannot navigate naturally |
| Fragile source coupling | Source schema changes break consumers |
| Missed relationships | Embedded columns cannot be linked/searched independently |
| Poor reuse | One-system shapes resist other teams |

**Best practices**

1. Identify real-world entities before source schemas.
2. Separate identity from observation/event.
3. Name for humans (`person.children`, not `person.linkedChildPersonObjects`).
4. Model domain → then map data.
5. Mark non-semantic technical types hidden when necessary.

### 2. Don't repeat yourself (rule of three)

If you built the same thing three times, refactor.

Goal: one canonical representation per concept; one canonical workflow per operation. One instance = coincidence; two = pattern; three = refactor.

**Anti-patterns**

- Multiple types share the same properties/links
- Same derived/action logic copied across types
- Near-identical team-specific types
- Copy-pasted workflows with minor variations

**Example**

Prefer one `Customer` (or `CustomerBase` interface implemented by genuinely distinct shapes) over `Sales Customer` / `Support Customer` / `Billing Customer`.

**Impact**

Maintenance burden, ambiguous context for agents, inconsistent behavior, wasted effort.

**Best practices**

1. Audit duplicates (same shape → one type + distinguisher, or shared interface).
2. Consolidate shared derived/action logic.
3. Unify team copies with security/filtering.
4. Apply the rule of three.

### 3. Open for extension, closed for modification

Protect core models. Enable builders to extend them.

Once field-tested in production, core structure should stay stable. Others extend via implementing interfaces or consuming existing objects — without editing the core.

**Anti-patterns**

- Frequent breaking changes to established types
- New use cases require modifying core types
- Teams edit shared interfaces/actions for local needs
- Security changes for one extension affect other consumers

**Example**

Certification on `Equipment`: prefer linked `Equipment Certification` + `Certifiable` interface over adding many nullable certification fields to core `Equipment`.

**Impact**

Breaking changes, God Object scope creep, entangled ownership, security leakage.

**Best practices**

1. Lock what is essential.
2. Design core types/interfaces for extension (linked types, new implementations).
3. Prefer extend over modify (linked type, interface, property namespace).
4. Enforce security boundaries so extension does not widen access.

### 4. Composition over deep hierarchies

Favor multiple inheritance via interfaces. Keep things pluggable.

**Anti-patterns**

- Deep single-inheritance chains that exist only to combine capabilities
- Combination types (`SchedulableBuilding`, `InspectableVehicle`)
- Workflows coupled to concrete types instead of interfaces
- New capability requires hierarchy restructure

**Example**

`Arena` implements `Building` + `SchedulableResource` — not `Asset → PhysicalAsset → Building → SchedulableBuilding → Arena`.

**Impact**

Combinatorial explosion, brittle hierarchies, limited reuse, semantic distortion (violates DDD).

**Best practices**

1. Capability/role interfaces (`Inspectable`, `Schedulable`, `Billable`).
2. Taxonomic interfaces for aggregation (`MilitaryAsset` ← Aircraft/Vessel/GroundVehicle).
3. Target interfaces in actions/functions/apps.
4. Compose multiple interfaces rather than deepen a chain.

## Pragmatism and tradeoffs

Principles are guides, not laws.

| Guideline | Detail |
| --- | --- |
| Steer without roadblocking | Ship something reasonable with a clear improvement path under deadline pressure. |
| Name tradeoffs explicitly | e.g. denormalization fine now; revisit past ~10k objects. |
| Prefer incremental improvement | Used imperfect Ontology beats perfect unused design. |
| Defend critical invariants | Naming, semantic clarity, security — hard to fix later. |

Treat the Ontology like production software, but prioritize business value over perfection.

# Ontology design: Structural guidance

Source: https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/  
Offline dump: [../sources/ontology-structural-guidance.md](sources/ontology-structural-guidance.md)

Neighbors: [Best practices](https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/) → this page → [Anti-patterns](https://www.palantir.com/docs/foundry/ontology/ontology-anti-patterns/)

## Normalization and derived properties

Store each fact once. Use derived properties for convenience.

Denormalized copies drift when sources change. Prefer normalization + derived access.

| Type | Characteristics | Tool | Example |
| --- | --- | --- | --- |
| Pre-computed | Same-object inputs; rare change outside pipeline | Pipeline transform | `fullName = firstName + " " + lastName` |
| Dynamically derived | Depends on links/actions/automations | Derived property | `directReportCount` from linked employees |

If an action-path must maintain a count manually, every action that affects it must update it — miss one and the value stays wrong.

**Anti-patterns:** same value on multiple types; stale copies; one real fact → N writes; manual counts instead of compute-from-links.

**Scale**

| Scale | Recommendation |
| --- | --- |
| < ~10k objects/query | Derived freely |
| > ~10k objects/query | Watch latency; selective denorm only as documented tradeoff |

**Best practices:** fact on the semantically owning object; derive aggregates at query time; monitor scale; document any denorm (rationale, SoT, sync strategy).

Related dump: [../sources/derived-properties.md](sources/derived-properties.md)

## Structs

Group semantically related fields into structs (address, coordinates, AI output + confidence/source/reasoning).

| Scenario | Example |
| --- | --- |
| Multi-field values | Address, geopoint+altitude |
| Values with metadata | LLM outputs with confidence/source/reasoning |
| Multi-valued + selection | Phone numbers with reducer for primary |

Prefer one `address` struct (main fields + metadata) over ten `address*` flat properties.

**Best practices:** related fields always used together → struct; clear field names/types; designate main field(s); reducers for multi-valued; keep AI metadata with the primary value.

## Interfaces

Primary tool for DRY and open/closed extensibility. Shared shape (properties, links, actions) implemented by many types; workflows target the interface.

| Scenario | Example |
| --- | --- |
| Common properties | `Inspectable` on Vehicle/Equipment/Facility |
| Shared workflows | Scheduling on `SchedulableResource` |
| Taxonomic grouping | `MilitaryAsset` ← Aircraft/Vessel/GroundVehicle |
| Multi-level abstraction | `SchedulableResource` extends `Trackable` |

Even when platform support is partial: define interfaces now; temporarily duplicate per-type workflows; consolidate when support lands.

**Best practices:** extract common shapes; capability vs taxonomy; target interfaces in workflows; extend interfaces for layers; scaffold now, consolidate later.

Related: [linked-pages.md](linked-pages.md) (interface overview + metadata). Offline: [../sources/interfaces-interface-overview.md](sources/interfaces-interface-overview.md)

## Links and object-backed link types

Links answer domain questions (which facility did this patient visit?).

| Link type | Use when | Example |
| --- | --- | --- |
| Direct | Meaningful relationship, no metadata of its own | Employee → Department |
| Object-backed | Relationship has dates/roles/status/allocation | Employee → VentureStaffing → Venture |

**Avoid:** FK-only noise links; stuffing multi-assignment metadata onto the source object.

**Best practices:** validate semantic meaning; use object-backed when metadata exists; expose direct or detailed view per workflow; name from each direction (see naming).

## Naming conventions

Optimize for human readability and agent navigability — hard to fix later.

| Element | Convention | Good | Bad |
| --- | --- | --- | --- |
| Object types | Singular concrete nouns | Patient, WorkOrder | Data, Item, Record |
| Properties | Concise, self-evident | age, lastInspectionDate | dtLastInspMod, nVAL01 |
| Links | Natural from each direction | department / employees | relatedItems, link1 |
| Dates | One convention across Ontology | createdDate, effectiveDate | Mixing createdDate + dateOfCreation |
| Ambiguous terms | Qualify | monetaryValue, riskScore | value, score |

**Best practices:** conventions before building; follow established Ontology patterns; qualify ambiguity; name links by relationship; review with end users.

## Security design

Design security semantically; least privilege.

| Layer | Controls | Example |
| --- | --- | --- |
| Row-level | Which objects | VIP patients → senior staff |
| Column-level | Which properties on visible objects | Clinical notes → care team |
| Cell-level | Intersection | VIP clinical notes → senior care team |

**Avoid:** duplicating Public/Restricted types for security (schema drift, DRY violation); over-permissive defaults; ad-hoc app filtering instead of ontology policy; misaligned boundaries.

**Best practices:** start restrictive; combine row+column; align to domain relationships; one type + policies; review new paths for access consistency.

Related dump: [../sources/configuring-rv-access-controls.md](sources/configuring-rv-access-controls.md)

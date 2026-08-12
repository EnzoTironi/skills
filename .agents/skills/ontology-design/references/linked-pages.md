# Linked pages fetched with the design trilogy

Pages explicitly neighboring or referenced from the best-practices / anti-patterns / structural-guidance documents. Full offline text under [sources/](sources/).

## Design chain (prev/next)

| Role | URL | Local |
| --- | --- | --- |
| Prev of best practices | https://www.palantir.com/docs/foundry/interfaces/interface-metadata/ | [sources/interfaces-interface-metadata.md](sources/interfaces-interface-metadata.md) |
| Best practices | https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/ | [sources/ontology-best-practices.md](sources/ontology-best-practices.md) |
| Structural guidance | https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/ | [sources/ontology-structural-guidance.md](sources/ontology-structural-guidance.md) |
| Anti-patterns | https://www.palantir.com/docs/foundry/ontology/ontology-anti-patterns/ | [sources/ontology-anti-patterns.md](sources/ontology-anti-patterns.md) |
| Next of anti-patterns | https://www.palantir.com/docs/foundry/ontology/overview-semantic-search/ | [sources/overview-semantic-search.md](sources/overview-semantic-search.md) |

## In-body references (fetched)

| Topic | URL | Why linked | Local |
| --- | --- | --- | --- |
| Interface overview | https://www.palantir.com/docs/foundry/interfaces/interface-overview/ | Structural guidance “interface documentation” | [sources/interfaces-interface-overview.md](sources/interfaces-interface-overview.md) |
| Derived properties | https://www.palantir.com/docs/foundry/ontology/derived-properties/ | Structural normalization section / sidebar | [sources/derived-properties.md](sources/derived-properties.md) |
| Metadata statuses | https://www.palantir.com/docs/foundry/object-link-types/metadata-statuses/ | Interface metadata “Learn more about statuses” | [sources/metadata-statuses.md](sources/metadata-statuses.md) |
| Restricted-view-backed types | https://www.palantir.com/docs/foundry/object-permissioning/configuring-rv-access-controls/ | Anti-pattern Department Silos + structural security | [sources/configuring-rv-access-controls.md](sources/configuring-rv-access-controls.md) |
| Law of the instrument | https://en.wikipedia.org/wiki/Law_of_the_instrument | Golden Hammer citation | [sources/law-of-the-instrument-wikipedia.md](sources/law-of-the-instrument-wikipedia.md) |
| Semantic search (Palantir models) | https://www.palantir.com/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/ | From semantic search overview | [sources/using-palantir-provided-models-semantic-search.md](sources/using-palantir-provided-models-semantic-search.md) |
| Semantic search (custom models) | https://www.palantir.com/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow/ | From semantic search overview | [sources/using-custom-models-semantic-search.md](sources/using-custom-models-semantic-search.md) |
| Document processing / chunking / PDFs | https://www.palantir.com/docs/foundry/ontology/document-processing/ | From semantic search overview | [sources/document-processing.md](sources/document-processing.md) |

## Summaries (agent-useful bits)

### Interface metadata

Interface resources carry RID, icon (dashed border), display name, description, API name, status (`active`/`experimental`/`example`/`deprecated`), and searchable flag (searchable ≤50 implementers; non-searchable ≤1000).

### Interface overview

Interfaces are abstract shapes (not dataset-backed). Object types implement one or more; interfaces can extend interfaces. Support varies by app (strong in Ontology Manager / Marketplace / TS v2 Functions; partial Actions/OSS/OSDK; not Workshop / TS v1 / Python functions at fetch time). Scaffold interfaces even when some workflows must temporarily duplicate per type.

### Semantic search overview

Embeddings associate text with Ontology objects; nearest-neighbor search powers operational search. Prefer Palantir-provided embedding models over custom-model path (custom tutorial marked no longer recommended).

### Derived properties (beta)

Runtime properties from other properties/links; respect security of involved objects. Known limits include OSv1 mixes, text search, some struct/OSDK/Marketplace gaps.

### Restricted views

Row-level access via restricted-view-backed object types. Edits can change property values that participate in policy and thus change who sees the object — RV row visibility and ontology object visibility can diverge after actions.

### Statuses

`promoted` (object types only, Ontology Owner) / `active` / `experimental` / `deprecated` / `example`. Active resources block delete and API-name changes. New resources default to experimental.

## Not fetched (site chrome only)

Sidebar links to unrelated Foundry areas (maps, foundry-rules, dynamic-scheduling, …) appear on every docs page HTML. They are **not** content references of the design trilogy and were not dumped. Fetch them only if a design decision depends on that product surface.

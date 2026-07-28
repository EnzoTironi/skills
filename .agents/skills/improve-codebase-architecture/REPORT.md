# Architecture Report Format

Present the architectural review as a concise Markdown report. The diagrams carry the weight; prose stays sparse and uses the vocabulary from the `codebase-design` skill.

## Header

Name the repository, reviewed scope, fixed point or time window, and any `CONTEXT.md` or ADR sources consulted.

## Candidate

Give each candidate its own heading and include:

- **Strength** — `Strong`, `Worth exploring`, or `Speculative`
- **Files** — the modules and paths involved
- **Problem** — one sentence describing the friction
- **Deepening** — one sentence describing the proposed architectural direction
- **Benefits** — up to four short bullets expressed as locality, leverage, interface reduction, or testability
- **ADR conflict** — only when a real conflict exists

Use a compact before/after table when exact mappings matter. Use Mermaid only when call flow, dependency structure, sequence, or seam placement is genuinely easier to understand visually.

### Mermaid guidance

- Keep diagrams top-down when more than five nodes are involved.
- Keep node labels short and quote labels containing punctuation.
- Show only the relationship needed to explain the candidate.
- Mark leakage or cross-seam access explicitly.
- Do not use remote scripts, external assets, or HTML event handlers.

Example:

```mermaid
flowchart TD
  A["Order intake"] --> B["Validation"]
  B --> C["Persistence"]
  C -. "pricing leak" .-> D["Pricing"]
```

Follow it with a second, smaller diagram only when the proposed deepening cannot be understood from a one-line mapping.

## Top recommendation

End with:

- the candidate to explore first;
- why it offers the most leverage now;
- the evidence that makes it timely;
- the next decision to resolve with `grilling`.

## Tone

Use exactly: module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality.

Avoid substituting: component, service, unit for module; API or signature for interface; boundary for seam.

Do not hedge or write generic benefits such as "cleaner" or "easier to maintain." Tie every claimed benefit to evidence in the codebase.

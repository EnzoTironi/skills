# Zoen Engineering Doctrine

This is the baseline for Zoen product work. Update project `CONTEXT.md`, ADRs, and specifications as decisions mature; those repository artifacts become the local source of truth.

## Product direction

Build a production-grade AI forward-deployed engineering platform inspired by Palantir Foundry, Clay, Harvey, Airtable, Brex, and strong consulting implementations, while preserving Zoen's prior architecture decisions.

The fastest path is not to fork Sim, Twenty, Teable, or another whole product. Own the Zoen kernel and extract bounded capabilities from mature systems at verifiable seams.

## Kernel

Model every customer operation through:

- **Noun** — a governed domain object with identity and lifecycle.
- **Link** — a typed relationship with provenance and temporal meaning.
- **Verb** — an intended action with preconditions, policy, idempotency, effects, and compensation.
- **Evidence** — immutable support for a fact, decision, execution, or measured result.
- **Policy** — a decision function over actor, tenant, noun, verb, risk, purpose, and evidence.
- **Approval** — explicit authorization tied to a proposed effect and expiry.
- **Action Gateway** — the only path for effectful execution; evaluates policy, approval, idempotency, and audit requirements.
- **Event** — append-only record of a state transition or execution outcome.
- **AgentRun** — bounded agent execution with purpose, inputs, model, skills, checkpoints, outcome, and status.
- **ToolCall** — proposed or executed external operation with arguments, policy result, approval, response, and provenance.
- **Value Metric** — customer outcome with source, baseline, measurement window, and validation status.

Agents propose and reason. They do not write directly to customer systems.

## Own versus borrow

Own these differentiating controls:

- ontology and context map;
- Policy Engine;
- Action Gateway;
- approval and interruption;
- audit and event store;
- provenance;
- value measurement;
- tenancy and isolation;
- client-owned export;
- AgentRun and ToolCall lifecycle.

Borrow or adapt bounded implementations when the seam is explicit:

- Sim for useful agent contracts and runtime ideas;
- Corteza for RBAC, audit, and export patterns;
- Windmill OpenFlow for durable workflow execution patterns;
- Odoo for domain-pack ideas;
- other systems only for a named component with source, boundary, replacement path, and verification.

Do not inherit a product's entire information architecture or domain model merely because one component is useful.

## Production change card

For every material component or model in production, record:

- name, purpose, owner, version, supplier;
- tenant and data categories;
- inputs, outputs, autonomy, and criticality;
- public interface and dependencies;
- policy and approval requirements;
- logs, evidence, provenance, retention;
- tests and production health signals;
- value metric;
- parallel-run or migration state;
- rollback, compensation, and stop mechanism;
- next review date.

Before a model change, supplier substitution, or architectural migration, present:

- impact;
- alternatives;
- cost;
- timeline;
- compatibility;
- parallel-operation plan;
- reversal path.

## Security and data

- Grant minimal, individualized, purpose-bound access.
- Protect credentials and never embed them in artifacts or logs.
- Log material changes and effectful operations.
- Process sensitive data only under recorded instructions and policy.
- Require equivalent obligations from subprocessors.
- Preserve tenant isolation in storage, execution, logs, caches, and exports.
- Return or delete data when its purpose ends; isolate residual backups under retention controls.
- Communicate material incidents quickly, ideally within 24 hours, with evidence and ongoing updates.
- Keep proportional documentary evidence available for customer verification.

## Delivery evidence

Every vertical slice must connect:

1. customer story;
2. affected nouns and links;
3. verb and policy;
4. testable seam and acceptance examples;
5. Action Gateway behavior;
6. audit and provenance evidence;
7. production signal;
8. validated value metric;
9. rollback or compensation.

Activity is not value. Tokens, tool calls, workflows, tickets, and hours are operational measures unless they demonstrably connect to a customer outcome.

## Architectural tests

Reject a proposed module when:

- callers must understand most of its implementation;
- it is a pass-through wrapper;
- it creates a seam with no real variation;
- tests must bypass its interface;
- it permits a direct write around the Action Gateway;
- it hides tenant, policy, approval, or provenance behavior;
- it cannot be replaced or rolled back independently.

Prefer a deep module when it concentrates complexity, gives callers leverage, improves locality, and exposes one credible test surface.

# Extreme Programming for Zoen

Use XP as a mutually reinforcing system of values, principles, and practices. Do not reduce it to TDD or a checklist.

## Values

1. **Communication** — keep product, domain, code, tests, and production evidence in the same language.
2. **Simplicity** — build the least system that delivers the next validated outcome; maximize work not done.
3. **Feedback** — shorten every loop: test, build, review, customer, production, and value.
4. **Courage** — surface uncertainty, remove obsolete code, reverse weak decisions, and say when evidence is absent.
5. **Respect** — protect people, customer data, shared code, and sustainable pace.

## Principles

1. **Humanity** — design the process around human needs, limits, trust, and accomplishment.
2. **Economics** — prioritize time-to-value, option value, cost of delay, and reversible decisions.
3. **Mutual benefit** — make present work help the customer, implementer, reviewer, operator, and future maintainer.
4. **Self-similarity** — reuse a sound problem-solving shape at story, module, system, and portfolio scales while checking contextual fit.
5. **Improvement** — do the best possible work now and improve the process with each cycle.
6. **Diversity** — seek distinct product, engineering, operations, security, and customer perspectives.
7. **Reflection** — inspect outcomes and process, then change behavior from evidence.
8. **Flow** — keep value moving in small complete slices; expose queues and blocked work.
9. **Opportunity** — treat problems as signals that reveal the next improvement.
10. **Redundancy** — combine complementary safeguards such as tests, types, review, policy, approval, and rollback.
11. **Failure** — use bounded experiments to learn cheaply; never hide failed assumptions.
12. **Quality** — do not trade quality for speed; poor quality slows future delivery.
13. **Baby steps** — make the smallest change that can produce useful feedback.
14. **Accepted responsibility** — authority and responsibility stay aligned; people choose and own commitments.

## Primary practices

| XP practice | Zoen operating rule |
| --- | --- |
| Sit together | Create high-bandwidth collaboration for product decisions; remote work must preserve rapid conversation and shared context. |
| Whole team | Include the customer/domain expert, product, engineering, operations, security, and affected users when their knowledge is required. |
| Informative workspace | Keep issue state, decisions, build health, production behavior, risks, and value evidence visible. |
| Energized work | Protect focus and a pace maintainable indefinitely; do not plan heroics as capacity. |
| Pair programming | Pair humans for difficult production code when possible; otherwise use an independent navigator/reviewer agent as an approximation, not a claim of equivalence. |
| Stories | Describe behavior in customer language with concrete acceptance examples and observable value. |
| Weekly cycle | Select, deliver, and review working tested stories with the customer each week. |
| Quarterly cycle | Maintain a revisable outcome horizon; do not freeze detailed scope for a quarter. |
| Slack | Include lower-priority work that can be dropped without endangering the outcome. |
| Ten-minute build | Keep the frequent verification path near ten minutes; isolate slower suites behind less frequent gates. |
| Continuous integration | Integrate every contributor's work at least daily through a protected mainline and automated verification. |
| Test-first programming | Observe the expected failure, make it pass minimally, then refactor while green. |
| Incremental design | Improve design as evidence arrives; avoid speculative frameworks and preserve deep interfaces. |

## Corollary practices

Adopt these on top of the primary practices when their prerequisites hold.

| XP practice | Zoen operating rule |
| --- | --- |
| Real customer involvement | Put an actual user or accountable domain representative inside the feedback loop, not only a proxy document. |
| Incremental deployment | Replace or introduce behavior one bounded slice at a time; use strangler and parallel-run patterns rather than big-bang migration. |
| Team continuity | Preserve working relationships and domain knowledge across cycles. |
| Shrinking teams | Let automation reduce required coordination and staffing pressure, while preserving continuity and avoiding arbitrary personnel targets. |
| Root-cause analysis | Trace escaped defects to the enabling system condition, fix it, and add a regression signal. |
| Shared code | The team owns the code collectively; modules have stewards, not private owners. |
| Code and tests | Keep durable behavior knowledge in executable code, tests, domain language, and essential ADRs; eliminate duplicative ceremony. |
| Single code base | Maintain one canonical product code line and explicit adapters or deployments, not divergent customer forks. |
| Daily deployment | Make daily production deployment technically possible; apply risk and approval gates rather than batching unrelated change. |
| Negotiated scope contract | Fix outcome, economics, safeguards, and collaboration rules; allow detailed scope to move with evidence. |
| Pay-per-use | Measure actual use and economic value where the business model and data permit; never invent value from activity metrics. |

## Preserve first-edition XP concepts

The second-edition practices rename or redistribute several original ideas. Preserve these explicitly:

- **Planning game** — customer chooses value while engineering estimates cost; repeat with new evidence.
- **Small releases** — release the smallest coherent customer outcome.
- **Simple design** — pass the tests, express intent, remove duplication, and minimize unnecessary interfaces.
- **Refactoring** — make frequent small behavior-preserving design improvements.
- **Collective ownership** — any qualified team member may improve any module under shared standards.
- **On-site customer** — maintain direct, frequent access to a real customer or accountable domain expert.
- **Coding standard** — automate conventions where possible and review only judgment.
- **Sustainable pace** — do not normalize overtime.

## Agent-assisted adaptation

- Humans remain responsible for customer value, risk appetite, and irreversible choices.
- Agents may implement, research, navigate, review, and diagnose within explicit authority.
- Independent agents reduce correlated reasoning errors only when they receive separate briefs and evidence.
- An agent pair is not a substitute for real customer involvement.
- AgentRun, ToolCall, approval, audit, and value evidence make the informative workspace machine-readable.
- Never use more agents as a substitute for smaller stories, clearer seams, or faster tests.

## Failure signals

Stop and correct course when:

- work proceeds without a real customer outcome;
- a branch remains isolated for days;
- tests are added after implementation only to ratify it;
- refactoring is indefinitely deferred;
- architecture is built for hypothetical future stories;
- a prototype is promoted directly to production;
- quality is traded for a date;
- velocity or ticket count is treated as customer value;
- an agent writes directly to production without policy, approval, and audit;
- detailed scope is fixed while feedback is ignored.

## Primary references

- Kent Beck with Cynthia Andres, *Extreme Programming Explained, Second Edition* — [publisher sample and contents](https://ptgmedia.pearsoncmg.com/images/9780321278654/samplepages/9780321278654.pdf)
- Agile Alliance — [Extreme Programming glossary](https://agilealliance.org/glossary/xp/)
- Martin Fowler — [Extreme Programming](https://martinfowler.com/bliki/ExtremeProgramming.html) and [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html)
- Ron Jeffries — [XP Revisited](https://ronjeffries.com/articles/018-01ff/xp-revisited-1/)
- Agile Manifesto authors — [Manifesto](https://agilemanifesto.org/) and [principles](https://agilemanifesto.org/principles.html)

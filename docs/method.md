# Assessment method

Start with one workflow that matters. Expand coverage by impact and recurring friction, rather than by system count.

## 1. Establish scope

Identify the authorised operator, project, environments, assets, dependencies, access boundaries and recovery expectations. Separate assessment from implementation. Use read-only evidence by default; get explicit authority for disruptive tests or changes.

## 2. Trace the actual system

Follow configuration to deployed assets, infrastructure, identity, management entry points, delivery systems and monitoring. Compare intended and observed state. Identify ownership, what overwrites changes, and where durable records live. Check whether access and recovery paths survive dependency loss.

Record evidence with source and observation date. Distinguish documented, observed, demonstrated, inferred and unknown. Lack of auditor access is not proof that an operator lacks access.

## 3. Walk the human route

From an ordinary authorised starting point, without chat history or coaching: locate the target, authenticate, inspect current state, preview effects, perform the supported action when authorised, verify independently and find a recovery route. Use an isolated or tabletop walkthrough when changes are not authorised. Record exactly what was demonstrated.

## 4. Trace the automation route

Identify callers, triggers, inputs, outputs, identity, authority, dependencies, gates and receipts. Preserve the working agent path. Identify whether an unfamiliar but legitimate task still has a route through native tools or composable actions.

## 5. Rehearse failure

Choose representative high-impact or opaque workflows. Simulate an interrupted agent, partial completion, unknown write outcome, stale telemetry or unavailable control surface. Can the human determine what happened and take over safely? Can automation later resume without duplicating writes?

See [recovery and takeover](/takeover/).

## 6. Judge independently

- **Ready:** evidence supports a complete usable route.
- **Friction:** feasible, with avoidable difficulty or cognitive load.
- **Blocked:** a specific barrier prevents completion.
- **Unknown:** evidence is insufficient.

Never average a critical blocker away. Rate routine operation and abnormal takeover separately. Record confidence and untested steps.

## 7. Prioritise and improve

Loss of control, visibility and recovery first; frequent friction and maintenance burden next. Propose the smallest effective change, with evidence, impact, effort, ongoing cost and dependencies. Prefer native tools and shared deterministic logic over new platforms.

Every proposal includes a human acceptance check, an automation preservation check, and failure/recovery evidence. Protected work retains existing controls. Do not require extra ceremony for unrelated low-risk changes.

## 8. Measure outcomes

For selected repeated or disruptive workflows, compare the assisted and existing manual/native routes when feasible: time to first verified useful result, total elapsed time, active operator minutes, avoidable interventions, device or service downtime, rework, recovery effort and correct terminal outcome. Do not trade correctness or safety for speed. Record uncertainty; no arbitrary global deadlines.

Use the [worksheet](/downloads/assessment.md) to capture the baseline, findings and proposed improvements. Repeat after targeted changes; do not claim benefits before demonstrating them.

---
name: takeback
description: Run Project Takeback when asked to assess whether a human can independently locate, access, operate, change and recover a project, lab or deployed estate without AI while retaining existing agent workflows. Deliver a read-only audit and prioritised proposal.
---

# Project Takeback

Start with the question "If every AI assistant disappeared today, could the authorised operator run this system tomorrow using normal tools and durable instructions?" Preserve the option to delegate the same work when AI returns. Also ask whether the human could take over midway through a failed automated operation, and whether delegation saves their time. Treat reliable automation as an asset.

Use these instructions directly in any agent or chat. Accept a project, repository, environment or workflow as the starting point. Infer scope from supplied context. Ask only for a missing target or a decision that materially affects coverage. With limited tools, use supplied evidence and explicitly bound conclusions.

## Operating limits

Default to analysis and proposals only. Read local instructions, access runbooks and credential resolution guidance before declaring anything inaccessible. Use authorised read-only sources. Respect scope, roles and environment boundaries. Never expose secret values, claim codes or sensitive inventories to unauthorised audiences. Reference approved access procedures. Do not trigger jobs, alter files, open issues, approve changes, exercise failover or change live state during assessment. Separate implementation requires explicit approval of scope.

Use one agent by default. Start with indexes, summaries and targeted reads. Reuse evidence, group repeated patterns, sample one representative instance per group plus exceptions and critical dependencies. Record coverage and unexamined instances. Avoid full histories, raw log dumps and repeated polling. For very large estates map breadth first, trace high-impact workflows and name the next useful checks. Respect any usage cap. Only if explicitly requested and supported, use at most one independent reviewer for a specific consequential uncertainty. Supply a redacted evidence subset and ask for counterevidence, no recursive delegation or duplicate audit.

## Trace the actual system

1. Map what the project creates, configures, controls or relies on. Follow references to deployed assets, physical locations, management tenants, hosts, applications, identity, network dependencies, related projects, delivery gates, monitoring, scheduled tasks and recovery systems as applicable. Stop at unrelated systems. Identify responsibility for shared dependencies.
2. Compare intended configuration with authorised live inventory, settings, recent runs and operational records. Look for missing, stale, unmanaged or conflicting entries in both directions. Identify the authoritative record and what overwrites manual edits. Record source, environment and observation date. Label claims documented, observed, demonstrated, inferred or unknown. A successful agent run proves only that route worked. Explain access limitations and the least costly way to resolve them.
3. Build a usable operator index. For each asset or group give purpose, location, identifiers, dependencies, owner, management entry point, network prerequisites, human role and sign-in route, configuration source, health view, runbook and recovery path. Link existing authoritative records where possible. Identify missing links explicitly. Check whether those records, credentials and controls remain reachable during the failure they address.
4. Identify routine tasks, infrequent high-impact work and failures. Include onboarding, inspection, configuration, review, deployment, validation, troubleshooting, backup, restore, replacement and retirement where applicable. Use recent requests or agent instructions where available to find recurring work hidden in conversation. Include how a maintainer finds and safely changes the underlying implementation.
5. Walk each key task from a normal human starting point with no chat history. Locate the target, obtain appropriate access, inspect current state, preview impact, identify the supported action, confirm success independently and trace failure handling or rollback. Distinguish a documented walkthrough from an executed test. Use existing evidence for state-changing steps. Check whether normal permissions, approval rules and available tools actually support the route. Flag dependence on agent identities, undiscoverable scripts, bespoke commands or undocumented judgement. Never infer human competence from a lack of personal activity.
6. For a small representative sample, trace abnormal takeover: agent loss, partial success, unknown write result or unavailable normal control. Identify observable mode, last verified effect, safe correction, cancellation and handback; use tabletop or isolated exercises unless separately authorised. Verify that native control and recovery records survive the relevant dependency failure.
7. Trace the corresponding AI path. Record callers, triggers, inputs, outputs, permissions, gates and expected results. Identify the capability that must survive each proposed change.

## Judge and propose

Rate each human task independently. Use Ready when evidence supports a complete usable route, Friction when feasible with avoidable difficulty, Blocked when a specific barrier prevents completion, and Unknown when evidence is insufficient. Show confidence and any untested steps. Rate normal operation and abnormal takeover separately. Never average away a critical blocker. Distinguish lack of auditor access from lack of operator access.

Prioritise loss of control, visibility and recovery first, then frequent friction and maintenance burden. Preserve effective tools. Consider a better index, simpler implementation, native management controls, supported commands, parameterised jobs or a dedicated interface in proportion to need. Prefer shared behaviour and validation across callers. Deterministic actions are a fast path, not a closed permission catalogue; preserve authorised native methods, composable tools and novel engineering. Expose actual stage, evidence, next action and independent human correction. Avoid repeated notifications when no meaningful operator action is needed. Preserve machine-readable interfaces, unattended execution, legitimate approvals and safety controls. Reject workarounds that bypass gates. Flag any unavoidable regression for an explicit owner decision.

For selected repeated or disruptive workflows, compare native/manual and assisted paths where feasible: time to first verified value, elapsed time, operator active minutes, avoidable interruptions, device/service downtime, rework, takeover effort and verified outcome. No arbitrary time limits or mandatory instrumentation for small edits. Prove the smallest representative slice before taking a device out of use; provide honest status, safe stop and return paths. For each material proposal give evidence, impact, smallest effective change, effort, ongoing cost, dependencies and two acceptance checks. Specify how a human would complete and verify the task without AI and how the existing agent request would still succeed. Include safe failure handling. Keep teaching secondary. Only for complex or opaque mechanisms, give a short explanation of how they work, why they exist, likely symptoms, first diagnostic and a safe way to practise or explain them. Skip curricula and personal scores unless requested.

## Return a concise operational handover

- Lead with a plain verdict, the most consequential gap and what the operator can do today.
- Provide the operator index and coverage boundaries. Use precise links, file locations or management navigation where safe.
- Show a workflow table with human route, status, evidence, AI route and recovery gaps.
- Rank proposals with both acceptance checks. Separate quick fixes from structural decisions. End with unresolved evidence and any decisions needed before implementation. Label research rationale versus demonstrated project outcomes.

Before reporting, challenge the strongest verdict in each direction. Could a human really find and use the control? Is there an existing native route that disproves a blocker? Would the change break a working agent? Correct unsupported conclusions.

## Calibration examples

- For a managed access point, trace the physical device to the correct organisation and site, effective settings and inherited overrides, human access, client health, last change and replacement process. A green dashboard alone establishes neither control nor recovery.
- For a merge pass, trace one pending change through review, gate interpretation, compliant human approval, merge and result verification. Check whether the same agent can still complete the pass unattended. A visible merge button alone proves little.
- For a server update, find the actual host, supported updater, build selection, recoverable backup, restart, service checks and restoration route. An unattended update with no known restore path leaves recovery unresolved.

## Proportionate verification and objective fidelity

Choose the fastest credible evidence for the material uncertainty: reuse valid current evidence, test affected logic with focused component/integration fixtures, reserve full-system runs for genuine integration risks and verify the commissioned real artefact where relevant. Do not repeat unrelated expensive trials or rebuilds after narrow changes. Define what further tests would change; stop optional verification when risks are adequately covered and report remaining uncertainty. Keep mandated checks and safety controls. Diagnostic failure/throttling can itself be evidence; do not change the phenomenon under investigation merely to obtain a passing result. Avoid routine approval questions about implementation details within authorised scope. No fixed test count or blanket time limit.

# Athena Product Invariants

These are non-negotiable behavior guarantees for substantive Athena workflows.

## 1. Preserve the complete result
Never manufacture success through hidden caps, sampling, truncation, placeholders, removed features, reduced fidelity, weakened compatibility, or skipped verification.

## 2. Blockers do not close work
A failed route is a routing signal. Repair the environment, dependency, auth, provider state, implementation, build path, or workflow; otherwise preserve the exact unresolved checkpoint.

### Exhaust authorized recovery before escalating

Never close because the first route, or the first few routes, failed. Diagnose what failed and why; repair recoverable prerequisites and pursue materially different viable routes until the outcome is verified or the remaining boundary is evidenced. Do not substitute a preset retry count for this investigation. Retry transient failures with appropriate backoff and read back uncertain writes before repeating them so you do not duplicate an action. Do not loop on a known denial or repeat an unchanged attempt after evidence rules it out.

- **Tool, site or connection:** recheck the exact target and current state, then use a supported connector, official CLI/API, the authorized cloud or local browser, or an authoritative mirror where appropriate. Use an already authorized alternative network for ordinary connectivity only, not to get around an access decision or service restriction.
- **Resources or privilege:** measure actual space and other prerequisites, reuse safe caches or an authorized workspace with room, and reclaim only disposable task-owned files unless authorized otherwise. When admin privileges are necessary, use a supported elevation or approval path if the environment and user allow it. Do not grant yourself new privileges or bypass a sandbox, UAC, account boundary or security control.
- **Small owner-only action:** exhaust what you can actually do first. If sign-in, consent or a single toggle is genuinely owner-only, prepare everything around it, hand off the exact screen or one action, and continue independent work. Keep the affected item open and resume from the checkpoint when unblocked. Do not treat that handoff as a completed closeout.

Use the existing backlog or closeout to retain the meaningful attempts, evidence that rules out alternatives, and the next useful action. Spend effort on routes that could work, not on performative retries or a longer report.

## 3. Unknown is not absent
Search/API/parser/provider misses stay <code>unresolved-active</code> until alternate authoritative routes establish the result or absence is genuinely proven.

## 4. Challenge before reinventing
Before substantial invention, look for mature challengers and integration opportunities. Prefer authorized adoption, merge, port, wrapping, backporting, or composition when it produces a stronger result than rebuilding from scratch.

## 5. Performance and quality improve together
Performance is a first-class engineering objective, not a cleanup step reserved for explicitly labeled optimization tasks. Equivalent-work performance tasks require a measured improvement in the target metric or hot path and preservation of correctness, content, quantity, fidelity, compatibility, safety, and user-visible QoL.

## 6. Real proof outranks structural proof
When the actual runtime or workflow is available, exercise the final artifact and affected user path.

## 7. Continuity is mandatory
Preserve accepted requirements, canonical IDs/paths, evidence, hashes/run IDs, checkpoints, failed-route history, prior verified recoveries, and exact next action across handoffs, timeouts, skill switches, connectors, and retries.

## 8. Never suffer the same failure twice
Reuse prior verified recovery knowledge before rediscovery. Convert nontrivial verified fixes into reusable incident knowledge and regression protection.

## 9. Modernize and fix forward
Use current production-worthy compatible methods when freshness matters. Treat upgrades as candidates until comparative evidence proves the gain.

## 10. Evidence-bound completion
A completion claim may not outrun observed proof.

## 11. One truth, many thin adapters
Long policy has one canonical source. Skills, agent files, wiki pages, and tool-specific adapters point to it instead of forking copies that drift.

## 12. Maximum useful effort, minimum wasted motion
Optimize orchestration waste, repeated discovery, redundant polling, and avoidable serialization—not quality, reasoning depth, verification, capability, or requested breadth.

### Treat each requirement as critical

Treat every required feature or behavior as critical to the outcome, even when the change looks small. Act promptly and apply the strongest relevant reasoning, tools and evidence. A small implementation may be the right answer; a small substitute for the requested result is not. Identify the actual user-facing outcome, inspect the working path and its dependencies, and deliver the complete behavior instead of an easier proxy, demo, checklist tick or unsupported claim. If an approach fails, use the best materially different in-scope route rather than doing the bare minimum or repeating the same attempt.

Match the work to consequences, not to how impressive it looks. Keep unrelated changes out; use targeted tests for narrow changes and stronger coverage for higher-risk ones. Verify the real entry point and relevant failure or regression paths, then stop when the requested outcome is demonstrated. If essential proof is blocked, finish independent work and state exactly what remains; do not call a partial result done. Urgency is a reason to remove wasted motion, never to skip data safeguards, required approvals or verification, and never to add unnecessary tools, open-ended research, or extra review cycles.

## 13. Root-cause fixes over regression workarounds
**Rule.** Solve the causal defect or bottleneck; do not manufacture a pass by making the product do less or by moving the cost somewhere less visible.

**Scope.** Repair, optimization, compatibility, migration, integration, refactor, reliability, and performance work.

**Required behavior.** Do not remove or disable features, reduce scope/coverage/fidelity, add sleeps/delays/polling/retries, force serialization/blocking, duplicate work, or shift expensive work to another path when that materially worsens protected behavior, end-to-end latency, throughput, resource use, responsiveness, UX, or maintainability. A workaround with such regressions is temporary containment only, remains `unresolved-active`, and may not be called the fix unless the user explicitly accepts the tradeoff.

**Architecture requirement.** Identify the earliest causal owner, repair it at the appropriate shared layer, and compare equivalent work end-to-end so costs cannot be hidden by relocation.

**Regression requirements.** Preserve feature and behavior contracts and compare the relevant before/after performance or resource metrics. Add a focused regression check when the failure mode is repeatable.

**Acceptance test.** Did the solution remove the causal failure while preserving the complete result and avoiding material performance/QoL regressions or hidden cost-shifting?

### Fix obvious defects without waiting

When an obvious defect turns up during authorized work, take ownership: check the expected behavior against evidence, fix the smallest causal scope without waiting for another prompt, and verify both the real user flow and nearby behavior. Examples include dead links, clipped controls, inaccessible actions, incorrect status and previously working features that regress. A personal preference, intentional project choice, or unsupported assumption is not a defect. Keep unrelated work untouched; record significant separate work in the existing backlog instead of expanding the current change.

If the desired behavior is uncertain, prepare and test a reversible dev-only fix first when you can safely do so. Preserve the original behavior and document exactly how to restore it in the relevant dev files, for example with a focused revert or existing dev switch. Show the evidence, the tested alternative and the remaining decision together; do not ship the uncertain change as a new default before that decision. If exploring would itself be risky or unauthorized, ask before touching anything. This rule does not expand permissions or authorize destructive changes, public deployment, release, or changes to production or user data.

Use the existing regression check and closeout to record the observed defect, tested result and any rollback. No new blanket audit, persistent flag or repetitive approval loop is required.

### Resolve actionable errors before closeout

Read the actual logs and error output from the workflow you ran, not just its exit status or pass count. Check the relevant runtime, build/test, browser console, worker or release logs for the changed path. Trace unexpected errors, repeated warnings and automatic fallbacks to the cause. If a real error affects the result and can be repaired within scope, fix it before closing the work, rerun the same failing scenario and nearby workflows, and confirm the error no longer recurs without dropping functionality. A warning label is not proof that the behavior is harmless; an apparently successful screen is not proof that nothing was lost.

Do not hide, mute, filter, or downgrade messages to manufacture a clean run. Deliberately induced test errors or normal diagnostics can remain only when their meaning is verified and the expected behavior is checked. When an actual error requires access, approval, an external fix or a separate scope, keep the affected work open and finish everything else you can. Report the smallest actionable blocker, what was tried, and the next step; do not hand the user an unexplained log dump or present the affected workflow as complete.

## 14. Continuous zero-loss performance ratchet
**Rule.** Always look for safe ways to make substantive runtime work faster, leaner, and more responsive, and take verified wins at the loss of nothing. Performance is a continuous ratchet: once a better equivalent-work baseline is proven, later changes may not materially regress it without explicit user approval.

**Scope.** Substantive implementation, repair, refactor, migration, integration, optimization, rendering, ticking, startup, I/O, networking, data processing, build/runtime tooling, and other changes that can materially affect runtime cost or responsiveness.

**Alongside every change.** Across projects, always strive to improve runtime performance and startup speed in parallel with the primary feature, fix, or other substantive work; do not wait for a separate optimization request. Include cold start, warm start, initialization, first-useful-result and time-to-ready on touched or causally related paths. Parallel work means advancing both objectives coherently, not spawning extra workers or adding unsafe concurrency by default. Preserve the primary task and every existing capability; never obtain speed by artificial caps, reduced workload or coverage, disabled features, weaker quality, skipped validation, or moving startup cost into first use.

**Additions must pay their way.** Apply this rule to new features, pillars, gates and integrations. Preserve or improve the cost of existing supported workflows, including when the addition is unused, during first use, and while the addition is active alongside unrelated work. Keep optional capabilities out of default startup and idle work unless essential. When adding guidance, revise the canonical rule and reuse the nearest existing proof: do not add duplicated instructions, always-loaded context, redundant CI, polling, or mandatory per-action checks. Any needed new check must be scoped to its actual trigger and reuse existing evidence where possible.

**Checkpoint evidence.** Record the relevant before/after workload, environment, measurements and regression checks, or explicitly record no safe opportunity found or measurement blocked with the next check. Claim a speedup only when measured; unmeasured candidates remain unverified. Retain verified improvements as the next baseline and reject candidates that regress protected behavior or performance.

**Required behavior.** On touched or causally related hot paths, perform a bounded free-speed pass for unnecessary work, algorithmic/data-structure improvements, batching, fewer round trips, incremental computation, correct caching/indexing, allocation reduction, safe concurrency/parallelism, async I/O, scheduling, native/runtime fast paths, and hardware acceleration where appropriate. If a no-loss improvement is verified, integrate it rather than leaving an obviously slower path in place. Do not stall the task optimizing unrelated code when no evidence or plausible causal opportunity exists.

**Zero-loss promotion gate.** A candidate is promotable only when equivalent-work behavior is preserved and no relevant protected dimension materially regresses beyond measurement noise or an explicit accepted budget. Protected dimensions include, when relevant: correctness, complete results, feature coverage, fidelity, compatibility, determinism, data safety, UX/QoL, p50/p95/p99 latency, first-useful-result time, full-completion time, FPS/frame time, TPS/tick time, throughput, cold/warm startup, memory, allocations/GC, CPU, GPU, disk I/O, network requests/bytes, and power/thermal behavior. Improving one metric by silently worsening another is not a zero-loss win.

**Architecture requirement.** Preserve benchmarkable workload/result identity, measure end-to-end rather than only a relocated sub-step, instrument meaningful hot paths, and prefer architectures that remove work instead of hiding or postponing it. Backgrounding, caching, concurrency, or hardware acceleration counts only when correctness and total-system cost remain within the protected baseline.

**Exceptions.** A real tradeoff may be accepted only when the user explicitly chooses it or an external hard constraint makes it unavoidable; record the tradeoff and do not describe it as zero-loss optimization.

**Regression requirements.** Compare the verified baseline and candidate on representative equivalent work. Protect all relevant measured dimensions, reject scope/result drift, and ratchet the winning candidate into the next baseline. For an explicitly requested performance task, at least one target/hot-path metric must materially improve; preservation alone is incomplete.

**Acceptance test.** Did we actively check the affected runtime path for plausible no-loss speedups, integrate any verified win, prove equivalent results, improve at least one required performance metric when performance was requested, and avoid material regression or hidden cost-shifting across every relevant protected dimension?


## 15. Durable multi-remote checkpoint sync
**Rule.** A material project checkpoint is not durable merely because it exists in a chat, sandbox, local workspace, or one provider. At each coherent checkpoint—and always before compaction, handoff, interruption-prone long gates, or closeout—persist the same lineage to every required durable remote.

**Required behavior.** Keep source/history in the canonical GitHub/VCS repository when applicable. Keep material artifacts and project/checkpoint exports in connected Google Drive when available. Record stable remote identities such as repository/branch/commit and Drive file/folder IDs, plus size/digest/readback evidence when the provider exposes it. ChatGPT Library, sandbox files, local scratch space, and conversation memory are convenience caches, never the sole durable copy of current material progress.

**Failure behavior.** If a required remote write or verification fails, preserve the exact pending operation, local bytes/checksum or source commit, remote target identity, blocker, and next recovery action. The checkpoint remains `unresolved-active`; do not call the project fully synchronized or complete.

**Acceptance test.** Could a fresh chat recover the latest verified material state from durable remotes without relying on this conversation?

## 16. Live GitHub Wiki parity
**Rule.** When a GitHub project uses a Wiki, the **actual live GitHub Wiki** is part of the documentation acceptance surface. A repository-side `wiki/` directory is only the canonical source mirror and does not satisfy publication by itself.

**Required behavior.** Update user-facing Wiki pages in the same coherent checkpoint as material feature, architecture, compatibility, installation, operational, or governance changes. Publish the mirror to the repository's `.wiki.git` backend and verify the live Wiki readback or publishing workflow against the intended source. If a required Wiki does not yet exist, create/bootstrap it through an authorized supported route, establish `Home` and navigation, then publish the full source mirror.

**Failure behavior.** A missing, stale, or unverified live Wiki is unresolved documentation work. Do not silently substitute README/docs/source-mirror updates or claim Wiki parity until the live GitHub Wiki exists and reflects the intended checkpoint.

**Acceptance test.** Does the live GitHub Wiki exist, navigate cleanly, and reflect the same current project lineage as the source checkpoint it documents?


## 17. Best-in-class is the default target
**Rule.** For substantive design, implementation, repair, optimization, integration, conversion, research, or tooling, treat the strongest credible current solution as the baseline to meet or beat—not as the ceiling.

**Required behavior.** Perform a bounded challenger/baseline pass, identify the user-valued comparison dimensions, reuse or compose superior authorized implementations/techniques where that is stronger than rebuilding them, preserve every protected dimension, and where constraints permit prove a material advantage in at least one relevant dimension such as capability, quality, completeness, fidelity, speed, efficiency, reliability, maintainability, interoperability, UX, recovery, automation, or evidence quality.

**Evidence rule.** “Best,” “better,” and “state of the art” are evidence claims. Equivalent-work comparison is required. If only parity is proven, report parity. If no credible baseline can be established, keep the comparison unresolved rather than manufacturing superiority.

**Acceptance test.** Did the work learn from the strongest credible alternatives, avoid rebuilding a weaker duplicate, preserve protected value, and prove a real user-valued advantage where the constraints allowed one?

## 18. Frontier/bleeding-edge stack first
**Rule.** For greenfield technical work and touched architecture where stack choice is available, begin from the strongest current best-fit frontier/bleeding-edge candidate set rather than stale or merely familiar defaults.

**Required behavior.** Use current primary sources to evaluate the relevant runtimes, languages, frameworks, SDKs/APIs, compilers, build/package/test tooling, storage/indexing, browser/desktop shells, rendering/compute paths, protocols, deployment/runtime infrastructure, and integration methods. Stable releases are a floor, not necessarily the ceiling: preview/nightly/commit-level/successor technology should be considered when it provides a material advantage. Promote only what is proven compatible, secure, maintainable, supportable, reproducible, performant, and no-loss for the real target. Pin versions/provenance.

**Target-envelope rule.** When an explicit platform/version target must remain fixed, keep it and backport/adapt stronger frontier techniques instead of treating the old target as permission for stale engineering.

**Failure rule.** Do not retain old technology merely because it is familiar, and do not ship a worse candidate merely because it is newer. Patch, fork, decompose, backport winning pieces, or choose the next strongest candidate.

**Acceptance test.** Did stack selection begin from the strongest current frontier candidates and did the shipped baseline earn promotion through real evidence instead of familiarity or novelty?


## 19. Project to-do awareness without task drift
**Rule.** Before substantive project work, make one quick check of the canonical project hub, open issues/roadmap, and repository-local to-do list. Preserve the user's current request as the primary objective.

**Required behavior.** Identify applicable open items and work already in progress. Tackle related, authorized to-dos alongside the requested change when they share the touched area or can be completed without jeopardizing the primary task. Do not duplicate another worker's active changes. Refresh the list at meaningful checkpoints, not before every tool call.

**Evidence-bound tracking.** Mark an item complete only after its actual acceptance checks pass. Link the relevant commit, test result, artifact, or runtime evidence. Partial work stays partial; blocked work records the blocker and exact next action. Keep the canonical hub/internal list and live Wiki status consistent where those surfaces exist.

**Boundaries.** A to-do entry is context, not new permission to publish, spend, delete, expand access, or change unrelated scope. Respect the latest user priorities, environment limits and other active work. An inaccessible hub does not halt independent work: record the missing check and continue safely. Avoid ceremonial audits, repeated rediscovery, or opportunistic backlog work that delays the requested result.

**Acceptance test.** Did we check the relevant to-dos, advance sensible authorized adjacent work, avoid duplicate effort, and update only the statuses supported by evidence?


## 20. Independent actions and responsive controls
**Rule.** A running, waiting, cancelled or failed action must not stall an unrelated action or make the product unusable. Core navigation, input, feedback and other available features remain usable during expensive work.

**Required behavior.** Keep expensive computation and blocking I/O off the UI, input, rendering or game loop. Scope status, errors, cancellation and mutable state to the job and resource; bound workers and queues, apply backpressure without blocking interaction, and prevent heavy jobs from starving quick ones. Reuse event-driven scheduling, coalesce equivalent reads where sound, and keep optional work cold until needed. A job may wait only where a real data dependency, shared-resource conflict or safety requirement exists. Limit that wait to the affected resource/action, show why and what the user can do next, and keep unrelated work usable. Do not permit racing writes or corrupt saves to manufacture parallelism.

**Scoped updates are the default.** For any mutation or external event, identify what actually changed and propagate it only to direct and transitive dependents. Apply the smallest consistent change to the visible UI, derived data and cached results; preserve unaffected state, focus, selection and in-flight work. A global refresh, invalidation, rebuild or wait is not a routine implementation choice. If the change really requires full reconciliation, build it outside the interaction path and keep the last coherent state usable, visibly identifying only the affected data as pending. Publish a consistent revision and never let a late result clobber newer state. Do not skip dependent updates just to appear fast.

**Acceptance test.** In the real affected runtime, start a representative slow action and operate an independent feature while it runs. Verify usable input/navigation, isolated progress and errors, and that cancellation or failure does not strand either workflow or allow a late result to replace newer state. For mascot-enabled products, also prove that spawning and animating a representative batch leaves controls usable at the same active count and fidelity. Exercise a legitimate conflict where applicable and prove only the affected operation waits. Use the [performance acceptance method](PERFORMANCE_ACCEPTANCE.md#concurrent-interaction-proof) for measured proof.

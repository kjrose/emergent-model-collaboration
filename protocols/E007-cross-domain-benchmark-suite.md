# E007 — Cross-domain benchmark suite for collaborative model systems

Status: proposed programme and draft protocol, 2026-12-21. No live model outputs collected under E007. This extends, rather than replaces, [E001](E001-topology-pilot.md); freeze each task family's protocol and private test corpus before confirmatory collection.

## Research question

Can structured communication between language models produce measurable collective gains beyond independent reasoning, additional inference, or selection of the best individual answer? Does the answer depend on the type of problem, group composition, communication topology, and evaluator?

The experimental object is the interacting system and its environment, not an anthropomorphic personality. We are interested in gains, losses, and interactions: creativity may benefit from diversity while exact reasoning might suffer from error propagation, for example. All directions, including null or negative effects, are publishable.

## Shared design

Block by task instance. For each block use the same initial instructions, model composition, model versions/surfaces, candidate count, allowed tools, and fixed final synthesizer. Randomize condition order and slot assignments; never expose answers or judge labels across conditions. Use fresh sessions, log exact public prompts and outputs with hashes, record visible model/settings/date and any uncontrolled context. Never collect hidden reasoning. Human-mediated web runs and API runs are distinct strata.

| Condition | Purpose |
| --- | --- |
| Single-shot, each model alone | Capability reference, not a budget-matched control |
| Three independent candidates, one independent self-revision each, fixed synthesis | Seven-call primary control |
| Three agents, directed-ring exchange, fixed synthesis | Seven-call limited communication |
| Three agents, all-to-all exchange, fixed synthesis | Seven-call dense communication |
| Same-model groups with identical topology | Separates diversity from communication |
| Best preselected single model given equivalent budget | Tests whether collaboration beats additional inference alone |
| Independent candidates + objective selection, when available | Tests whether discussion adds value over search/selection |

Round 1 independent; freeze all outputs before round 2. All round-2 messages are synchronous and drawn only from round 1. Preserve all candidate outputs, not just the final answer. Match call counts in the primary contrast; the number of input tokens and information available will differ. Report tokens, cost, latency and tool calls when measurable; perform separate cost/token-matched experiments where possible. Record missing resource measurements explicitly; disable tools for closed-book tasks and give equal tool budgets for open-tool tasks.

Predefine the group composition and synthesizer; rotate or rerun with alternate synthesizers as sensitivity analyses. Compare same-model vs diverse groups with topology held fixed; do not claim a diversity effect from a single team pairing. Candidate identity can leak through style: label with random IDs, log leakage, and evaluate blind.

## Task families

| Track | Task and proposed primary outcome | Independent measurement |
| --- | --- | --- |
| A — Creative writing | Constrained short fiction, humour, persuasive or technical prose; mean blinded quality rating | Human readers rate originality, coherence, craft, task fidelity; randomized pairwise preference secondary |
| B — Real-world outcomes | SEO content/technical improvements against a measurable goal | Pre-registered organic clicks or qualified conversions; matched page clusters, untreated controls, search data, equal implementation effort and observation windows |
| C — Formal reasoning | Newly generated math, logic, optimization and code tasks | Exact oracle or independent tests: valid optimal witnesses, proof checking, hidden unit/property tests, exact correctness |
| D — Conversational human-likeness | Consenting human–human and human–model conversational trials | Blinded judges classify partner as human/model after a fixed-length chat; classification and confidence; human baseline, false-positive rates |
| E — Novel idea generation | Generate hypotheses, mechanisms, algorithms, research proposals or product concepts under specific constraints | Blinded expert novelty and usefulness/feasibility ratings, independent prior-art search, testable predictions; where possible build/test an artifact |
| F — Epistemic calibration and error correction | Detect false premises, misleading evidence, and flawed peer conclusions | Ground truth, Brier score for probabilistic predictions, correction and regression rates, false claim adoption; abstention tracked |
| G — Long-horizon execution | Repair a sandboxed application, solve a multi-stage plan, or complete a data transformation | Hidden acceptance tests, completed subtasks, budget, time and recoveries, without granting consequential real-world permissions |
| H — Specialization and distributed information | Give agents different clues or complementary tool/data access, with the joint answer requiring integration | Exact task completion, information recovered, message efficiency; compare against a centralized agent given the same union of clues |
| I — Strategic coordination | Cooperative hidden-information puzzles, resource allocation, and non-harmful adversarial games | Objective team payoff, regret against known solutions, resilience to one unreliable participant, fairness/constraint violations |

A and E are distinct: eloquence or novelty of presentation does not establish substantive novelty. D evaluates behavioral indistinguishability in a specified context, not consciousness, personhood, or general intelligence. Do not contact or impersonate unsuspecting people. B is a field experiment, not a test of eloquence; no black-hat SEO, undisclosed client data, deceptive claims, live production changes without authorization, or competing treatments on the same interfering page clusters.

## Track-specific measurement safeguards

### A: Human-rated creativity

Create a diverse private corpus of briefs with objective constraints and genre strata. Recruit consenting adult reviewers (writers/editors and general readers, reported separately); do not tell them which outputs are model-generated or disclose condition/model identity during scoring. Include consented human-authored comparison pieces where feasible, matching briefs and budgets. Randomize display order, use pseudonymous IDs, normalize presentation without rewriting content, show the original brief. Require at least three independent ratings per artifact in the pilot. Score on anchored 1-5 scales: originality, execution/craft, coherence, and brief adherence; predefine their unweighted mean as the quality outcome. Also record paired blind preferences and constraint violations. Estimate agreement and uncertainty; preserve disagreement rather than treating majority vote as truth. Check length and genre effects. Keep human participant data private; share de-identified aggregate results only with consent.

### B: External outcomes / SEO

Start with a frozen snapshot and a sandbox technical SEO fixture: assignment is scored against independently specified crawlability, indexability, structured data validity, broken links and other hidden checks. For external performance, recruit only authorized sites/pages. Define eligible similar page/topic clusters before randomization; cluster assignment avoids overlapping keywords/internal linking spillover. Obtain pre-treatment data (suggested 28 days), stratify by baseline traffic and topic, and randomize clusters across treatments and a no-change control. Use equal publication windows, implementation resources and normal quality review; document concurrent edits, campaign changes, algorithm shocks, seasonality, query cannibalization and indexing lag. Suggested primary outcome: change in non-brand organic clicks per cluster relative to control over a frozen 8-12 week window, normalized to reporting days. Track impressions, CTR, indexed pages and qualified conversions as secondary outcomes; no switching endpoints after seeing results. Freeze search data extraction and eligible cluster rules before launch. Pilot estimates determine required sample size; insufficient traffic or interference may make a live test inconclusive.

### C: Exact reasoning

Use E001's maximum-independent-set generator/scorer first; add newly generated SAT/constraint satisfaction, combinatorial optimization, program synthesis and logic tasks from private seeds. Validate every candidate, require witnesses rather than answers only, and keep keys and hidden tests outside prompts and public commits until data collection is frozen. Separate correctness, partial objective gap, validity and solution diversity; use proof checkers where feasible and independent experts for open proof tasks. Calibrate difficulty independently of confirmatory runs to avoid ceiling/floor effects.

### D: Turing-style evaluation

Recruit informed consenting volunteers as interlocutors/judges; recruit consenting human comparators. Inform participants that they may encounter humans or models without disclosing trial assignments. No private identities, fabricated personal claims to real third parties, or non-consensual deception. Use separate fixed asynchronous text sessions, equal turn/time budgets, balanced human/control trial assignments, standardized formatting and no provider cues. Randomize order and avoid repeated judge exposure to the same prompt. Report model-as-human classification rate with uncertainty, human-as-model false positives, discrimination accuracy and confidence. An indistinguishability claim requires a predefined equivalence margin and adequate power, not merely a failure to reject difference. Rate conversational coherence separately.

### E: Discovery and useful novelty

Freeze a domain and known prior-art corpus/check date; ask for a specific problem, proposed mechanism, distinguishing claim, feasible falsification test, anticipated failure mode and relevant existing work. Independently search prior art after anonymized collection and before expert rating; evaluators must verify cited sources. Score novelty relative to the reviewed corpus, usefulness, soundness and testability separately. Do not count renamed known ideas, implausible novelty, or hallucinated references as discoveries. For feasible candidates, run the proposed test/build under equal follow-up budgets and report empirical success, negative results and cost. State that novelty cannot be established globally by a limited search.

### F–I: Process and distributed cognition

F: Randomly vary peer claim correctness/exposure; score adoption of seeded false claims, correction of true errors, overconfidence, and appropriate uncertainty. G: use isolated versioned sandboxes, hidden tests and reset between arms; introduce a controlled change midway for recovery experiments. H: distribute independently necessary evidence among agents; include no-communication control, centralized union-of-information control, and equal-total-information controls where feasible. I: define deterministic scoring rules, payoff budgets, and controlled information asymmetries; compare coordination against independent and centralized planning. Log message trajectories and transformations. These tracks test mechanisms rather than just final quality.

## First executable study and phases

1. **E001 dry run:** choose three previously unseen generated graph instances of varied calibrated difficulty, three visible model labels (e.g. ChatGPT, Claude, Grok if available/authorized), fixed synthesizer, and all three existing E001 conditions. 3 tasks × 3 conditions × 7 calls = 63 public model calls. Register task seeds/hashes, randomization, metadata and retry rules before starting. This is workflow validation, not statistical inference. Run the existing test suite first. No live calls should be made until model access and execution surface are confirmed.
2. **E001 exploratory pilot:** run the existing 12-instance design (252 calls), report task-paired results and all failures. Do not recycle dry-run tasks or optimize prompts on held-out instances.
3. **E007 feasibility:** build and freeze independent scoring fixtures for F and G/H first, then a small A/E blinded rating pilot. Initially use 8 tasks per selected family, each with independent-revision and all-to-all schedules (112 calls per family, excluding one-shots/supplementary controls). These counts are planning estimates, not power calculations. Add the ring and homogeneous/computation-matched arms in a separately planned study.
4. **Field and human studies:** conduct B live and D only after authorization, participant consent and ethics/privacy review appropriate to the research setting; power and feasibility calculations, recruitment, and data retention must be registered in advance.
5. **Confirmatory cross-domain study:** estimate task-level variability from exploratory data, decide practically meaningful effect sizes per family, power the paired design, freeze analysis and publish the protocol commit/hash before collecting held-out outcomes.

## Analysis

Primary contrast within each family: all-to-all versus independent revision, matched by task and composition. E001 retains its own three-condition primary hypothesis. Report effects in native outcome units and interval estimates over task-level blocks; reviewers, repeated runs and candidate messages are not independent tasks. Use mixed-effects or blocked/randomization analyses appropriate to each endpoint (with task/reviewer/cluster dependence accounted for), preregister comparison adjustment, and report family-level heterogeneity. Do not average incompatible measurements into a single intelligence score. Measure correction vs regression, candidate diversity, calibration, failure/timeout rates, cost and latency in addition to outcome quality. For missing runs, use predeclared retry/exclusion rules and intention-to-observe accounting rather than silent deletion; human attrition and unavailable provider metadata are limitations.

Test the strongest alternative explanations: more calls, larger effective context, better individual model, a strong synthesizer, candidate selection, evaluation preference for a provider's style, contamination, and shared rather than independent errors. Seek reproducibility across fresh tasks, model combinations and time. Positive results must survive these controls before attributing gains to communication or diversity. Negative results should be recorded alongside positive ones.

## Data and governance

Commit only protocols, generators, scoring code, reviewed manifests and approved de-identified artifacts/aggregate results. Keep held-out tasks, seeds/keys that reveal answers, participant identities, client data, raw sessions and credentials private. Use task/run identifiers, timestamp, version/settings, topology, exact permitted message transcript, resource accounting, objective outcome or blind rating, failures and deviations in the run manifest. Obtain permission for each model surface and field intervention. Separate confirmatory from exploratory findings, and never describe pilot data as proof of emergence or capability beyond the sampled tasks.

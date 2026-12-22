# CN-002 — Emergent behaviour as the primary object of study

**Status:** Working conceptual note and proposed experimental directions, 21 December 2026. No empirical result. Companion to [CN-001](CN-001-defining-collective-intelligence.md), [E001](../protocols/E001-topology-pilot.md) and [E007](../protocols/E007-cross-domain-benchmark-suite.md).

## 1. Research orientation

The purpose of this programme is to characterize the emergent behaviour of interacting computational agents. Collective task performance is one observable, not the object of study in its entirety. Beneficial, harmful, neutral and apparently purposeless emergent phenomena are all relevant.

Questions such as "does a group outperform a single model?" are valuable controls, but they do not tell us how the group develops its behaviour. We want to discover which macroscopic patterns arise from local interactions, how those patterns depend on network structure and agent composition, and when they change in response to perturbations. This is a complex-systems problem rather than merely a model leaderboard.

We use a deliberately operational conception of interaction-dependent emergence: a reproducible system-level pattern of observable behaviour whose distribution or temporal dynamics changes under specified interventions on the relationships among constituent agents, beyond what a specified non-interacting or non-feedback null model predicts. This formulation is relative to the chosen observable, null, task and resource envelope. It does not establish strong emergence, irreducibility, consciousness, or a universally accepted philosophical definition.

A positive intelligence gain (CN-001) is neither necessary nor sufficient to demonstrate a particular emergent behavioural mechanism. Collective impairment may be among the most informative outcomes.

## 2. Microdynamics and macrodynamics

Consider n agent slots, with observable states x_i(t) built from agent i's public responses and task-relevant history up to round t. This is not a claim to observe the model's hidden internal state. Let G(t) be the directed communication graph; messages are observable transmissions routed along its edges. Let e(t) describe externally imposed task information, tools and perturbations.

A schematic stochastic dynamical model is

$$x_i(t+1)\sim K_i(\cdot\mid x_i(t),\{m_{ji}(t):j\to i\in G(t)\},e_i(t)).$$

The history represented in x_i may be sufficient to reproduce the observed prompt but need not render a proprietary model Markovian. Provider routing and hidden state may remain unknown. Do not infer internal motives from public language.

For a complete observed history H_t, let

$$M_t=\Phi(H_t)$$

be a pre-specified macroobservable. Examples include the prevalence of a particular verified claim, diversity of candidate solutions, distribution of conversational functions, and network influence under randomized exposure. Study the stochastic trajectory (M_0,...,M_T), not just M_T or the final synthesized response.

One formal research objective is to identify low-dimensional macroscopic descriptions whose predictive validity generalizes to new tasks, model instances and topologies. Candidate models may include stochastic contagion, interacting particles, consensus dynamics, threshold models, or evolving networks. Fit and validate them on separate data. The right coarse-graining is an empirical question.

## 3. Candidate phenomena and measurements

| Phenomenon | Operational observable | Discriminating control |
| --- | --- | --- |
| Consensus and polarization | Pairwise disagreement over predefined answer states or claims; distribution of opinions over rounds | Independent revision with same task, common evidence and calls |
| Error contagion | Adoption rate, correction/regression, propagation depth of verified true and false claims | Randomized correctness and recipient exposure |
| Spontaneous specialization | Stable differentiation of functional contributions (proposal, verification, counterexample, synthesis) without assigned roles | Randomized identity/slot assignments; no exchange; fixed externally assigned roles as positive control |
| Influence concentration | Causal change in recipient responses after a particular agent's message is delivered/withheld | Randomized message exposure and identities; distinguish repeated agreement from influence |
| Collective memory | Retention or reconstruction of task-relevant information after controlled removal of a message/history/participant | Matched external memory and prompt access |
| Path dependence | Different outcomes under different randomized exposure order with same evidence under study | Matched permutations and independent restarts |
| Recovery and adaptation | Time to correction or restored task performance after a standardized perturbation | Matched no-perturbation and replacement controls |
| Novel recombination | Verified combination of independently contributed components into an artifact not found in first-round outputs | Independent synthesis, no-exchange ensemble, blinded provenance coding |
| Oscillation or abrupt regime change | Changes in time-series properties as connectivity, message budget or diversity varies | Replication, finite-size effects, null-model and out-of-sample checks |

These are candidate constructs, not results. Some may be no more than local response tendencies amplified by routing. That can itself be explanatory. Roles or communities must not be inferred from a memorable example or an LLM's self-description. Use independent annotation of public function and verify inter-rater agreement; avoid anthropomorphic labels. For functional role differentiation use a fixed codebook and distinguish slot, model/provider, assigned role and task effects.

An illustrative agreement order parameter for categorical answers a_i(t) is

$$q_t=\frac{2}{n(n-1)}\sum_{i<j}\mathbf 1\{a_i(t)=a_j(t)\}.$$

For nonunique correct solutions, use an equivalence relation on claims or explicitly separate witness diversity from disagreement about correctness. A rise in q_t means convergence under the chosen representation, not necessarily improved intelligence. Pair q_t with independently scored correctness, so convergence on a false answer remains visible. Invalid, missing, or ambiguous responses are tracked separately under a fixed coding rule.

## 4. Null models, feedback, and interventions

A network may produce correlated outputs solely because models share a task, initial evidence, training distributions or prompts. The right comparison is not necessarily the product of marginal output distributions. A meaningful null preserves the common task and other common causes.

Use nested controls:

1. **Independent revision:** same participants, tasks, rounds and final evaluation; no peer messages.
2. **Independent ensemble with fixed synthesis:** tests effects of selecting/combining independent candidates.
3. **Yoked open-loop replay:** recipients receive peer messages generated by an independently executed reference trajectory on the same task/configuration, but their own responses cannot affect subsequent peer messages. Preserve round structure, recipient routing, and token/format budgets as far as feasible. This retains exposure to task-relevant social information while breaking live reciprocal feedback. Cross-fit or independently generate donor trajectories and account for donor dependence; observe inevitable differences in message relevance to the recipient's own path. The contrast estimates the effect of closed-loop interaction as implemented, not a perfectly isolated metaphysical property.
4. **Closed-loop interaction:** each round's outputs affect the subsequent inputs of appropriate peers; no external steering. Compare with independent and replay conditions.
5. **Centralized information control:** one decision-maker receives the union of initial information at comparable resource budget.
6. **Synthetic or mechanistic local-policy models:** fit elementary update rules to isolated interventions and test whether jointly simulating them predicts larger system dynamics. Failure of a simple null is not proof that no micro-level explanation exists.

Randomize or deliberately vary edges, order, group size, identity labels, model diversity, interaction duration, availability of truth signals, and message bandwidth. Separate exogenous interventions from outcomes (e.g., centrality assigned by graph vs influence measured from responses). No human intermediary should add commentary, select only interesting exchanges, or guide a targeted conclusion in the primary protocol. Log any such deviations.

For perturbation experiments, define the intervention point in advance; change one controlled property (introduce a withheld factual clue, replace one agent with a fresh instance, remove an edge, or introduce a verified counterexample). Include sham or no-change controls. Measure the downstream response trajectory rather than only the before/after endpoint. For model replacement, separate changed identity/capability from refreshed context, and use same-model fresh-agent controls.

Claims of thresholds, hysteresis, phase transitions or attractors require specific parameter sweeps, repeated trajectories, uncertainty, finite-size checks and alternative explanations; a three-agent conversation containing an abrupt shift is not a phase transition in the mathematical sense.

## 5. Proposed first dynamical experiment

After the existing E001 manual harness is validated, implement a separate multiround experiment tentatively designated **E008 — Feedback, consensus and error propagation**. This is a design sketch, not preregistration:

- Use generated combinatorial or logic instances with objective answer/witness checks and calibrated difficulty, private held-out seeds, three agent slots and at least four synchronous rounds per slot. Start all agents independently and freeze each round before the next.
- Demand a short machine-readable public answer and candidate claim IDs together with a free-form explanation; validate the structured fields independently. Do not collect hidden reasoning. Keep the task and exact exposure history.
- Determine whether to include pre-registered, randomized verified false/true peer-claim interventions in a separate factorial arm. Avoid treating model agreement as ground truth.
- Compare independent revision, yoked open-loop replay and closed-loop all-to-all exchange. The replay donors must be separately collected; compute donor and evaluation costs and do not treat one donor trajectory replayed multiple times as independent evidence. Add directed ring and increased group-size conditions only in a planned extension.
- Primary process outcomes: trajectories of agreement and independently scored fraction correct; preregister contrasts for late-round agreement and early-to-late correction/regression. Final task correctness is secondary for this mechanistic study.
- Secondary: time to stable agreement, rate of false-claim adoption, output diversity, role differentiation, and individual resource use. With small numbers of rounds, do not claim long-run convergence.
- Use paired task blocks, randomized conditions and model-slot permutations. Repeat trajectories to separate task effects and stochastic variation. Estimate uncertainty at the task/donor block level, not by treating messages as independent. No selective retries; record all failures.
- An initial small dry run is workflow/coding validation only. Freeze primary metrics, sample size, model labels, budgets, donor assignment, scoring, exclusions and analysis before a separate exploratory pilot or confirmatory study.

**Falsifiable questions:** Does closed-loop communication alter the agreement trajectory relative to open-loop replay? Are changes explained by correctness transfer or by adoption of incorrect claims? Does a fitted local update model predict those dynamics on unseen tasks? Do observed differences persist across model composition and topology?

If closed-loop exchange has no reproducible effect beyond the relevant nulls, record that as a negative result. The programme is not committed to proving emergence.

## 6. Relation to complex-systems research

Mark A. Bedau, "Weak Emergence", *Philosophical Perspectives* 11 (1997), 375–399. [Author's paper](https://people.reed.edu/~mab/publications/papers/weak-emergence.pdf). Bedau develops a notion in which macroscopic properties depend on microdynamics and external conditions and are derivable through simulation. Our operational comparison is narrower and empirically testable; it is not a proof of Bedau's simulation-only derivability criterion.

In relation to [CN-001](CN-001-defining-collective-intelligence.md), the quantity J_D(S) measures goal achievement, while Phi(H_t) captures behavioural structure. We want a theory that explains both the macroscopic dynamics and when those dynamics contribute positively or negatively to collective intelligence. Existing model-debate work in [related-work.md](related-work.md) motivates the comparison controls; a fuller survey of consensus, complex networks, information propagation, distributed cognition and causal inference is required prior to asserting novelty.

## 7. Longer-term theoretical agenda

- Establish minimal local interaction rules sufficient to reproduce observed group-level phenomena.
- Characterize how network topology, error correlation and information complementarity jointly constrain the possible macrodynamics.
- Look for invariants, scaling relationships and coarse-grained transition models that survive changes in individual model family.
- Prove results for tractable abstract agent models, then test their applicability to actual model interactions.
- Use E007's domains to determine whether a phenomenon is task-specific or general, and how it relates to measured collective performance.

The scientific object is the interacting system. Language models are a particularly interesting family of constituents, not a reason to abandon ordinary standards of complex-systems science.

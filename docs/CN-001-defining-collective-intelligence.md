# CN-001 — Defining and measuring collective intelligence

**Status:** Working conceptual note, 21 December 2026. Proposed definitions and estimands, not established results or a claim of priority. Companion to [E001](../protocols/E001-topology-pilot.md) and [E007](../protocols/E007-cross-domain-benchmark-suite.md).

## 1. Motivation

Collective intelligence is not synonymous with model intelligence, number of participants, consensus, fluent conversation, or performance improvement due merely to running more inference. We need definitions that admit both beneficial and detrimental interaction and can apply to artificial, human, and mixed systems.

**Collective intelligence (CI):** the capacity of a system of interacting or coordinated agents to acquire, integrate, transform and apply information toward the achievement of goals.

**Emergent collective intelligence (ECI):** a measurable increase in goal-achieving capacity attributable to inter-agent interaction, beyond the independent capabilities, initial information, resources and aggregation available under specified comparison conditions.

The second is an operational, weak-emergence notion, not a metaphysical claim. It does not demand that a collective be conscious, that its components be individually intelligent, or that it solve an uncomputable problem. A collective may exhibit intelligence yet have zero or negative interaction gain. Emergence is always relative to a defined task distribution and comparator class.

## 2. Formalization: intelligence as task-conditioned capacity

Let a task instance X include a goal, state of the environment, admissible actions, information observations and a scoring rule. Let X ~ D for a specified task distribution. A bounded system S is described by

- V: agent slots (not necessarily distinct underlying model families);
- pi_i: agent policies, including model/settings, context, memory, tools and stochastic dynamics;
- G_t: directed communication graph at round t, with edge/channel constraints and scheduling;
- I_i: initial information available to each agent; observations and tool access may be updated by the environment;
- A: final action/output rule, such as a synthesizer, voting mechanism or objective candidate selector;
- B: resource envelope, expressed as a vector of calls, tokens/compute where observable, wall time, cost, tool access and communication bandwidth; and
- E: external environment and verification mechanism.

All agents, including a learned synthesizer or human coordinator if one influences outputs, belong within the system boundary and resource accounting. A mere fixed scoring oracle used only for evaluation is outside the agent system. If used to select candidates it is part of the system.

For a task score u_X(Y) (larger is better) evaluated independently for system output Y = S(X), define

$$J_D(S;B)=\mathbb E_{X\sim D,\,\omega}[u_X(S_B(X;\omega))],$$

where omega captures run randomness, including stochastic judges when scoring relies on humans. Scores must be anchored to the task and its meaningful baseline; for binary correctness, J is the success probability. For tasks with multiple important outcomes, report the vector of expectations, not a forced composite. Conditions that violate the resource or action constraints are infeasible, not successes.

One can optionally define a capacity frontier over a specified admissible family of protocols P:

$$C_D(P;B)=\sup_{S\in P:\,\mathrm{cost}(S)\preceq B} J_D(S;B).$$

This distinguishes the measured performance of a particular implemented protocol from the best attainable performance in a restricted design class. Finite experiments estimate the former; they generally cannot identify the supremum. A single test score cannot identify a context-independent intelligence quantity.

The more general cross-domain CI profile is J(S) = (J_D1(S), ..., J_Dk(S)) with one explicitly named and independently validated outcome per domain. Test for generality across task families rather than presuming a single scalar. If enough task families and system configurations are available, a latent factor model is a separate exploratory hypothesis; check measurement invariance and out-of-sample predictive validity.

## 3. Interaction gains: three different questions

Define a baseline S_0 through a specified intervention on the collective protocol. Keep the task distribution, initial allocation of information, agents, permitted tools, final aggregation rule and resources fixed as far as possible. Define the expected interaction contrast

$$\Delta_{\mathrm{int}}(D,B;S,S_0)=J_D(S;B)-J_D(S_0;B).$$

The primary S_0 for E001/E007 is independent candidate generation + independent revision + the same fixed final synthesizer, with the same calls. Changing peer exposure is the primary treatment. Because peer exchange itself changes what is received and possibly input token count, call matching identifies the effect of the *communication protocol as implemented*, not automatically the effect at equal computation. Separate resource-matched studies and sensitivity analyses are needed.

Define other contrasts rather than substituting weak controls:

| Contrast | What it asks |
| --- | --- |
| Single-model gain | Does the group beat a preselected individual under an equivalent specified budget? |
| Aggregation gain | Does a non-interacting ensemble beat the individual? |
| Interaction gain | Does exchange beat independent generation/revision with the same aggregation rule? |
| Centralization gain | Does a distributed interacting group beat a centralized agent given the union of its initial information and equivalent permissible resources? |
| Diversity gain | Does a heterogeneous group beat a homogeneous group with the same communication protocol and matched resources? |
| Topology gain | Does one communication graph outperform another with assignment, timing and resources appropriately controlled? |

All are relative quantities. A positive interaction gain alone is evidence of benefit relative to the designated no-exchange control. A stronger claim requires outperforming the prespecified relevant alternatives, including best budget-matched individual and independent aggregation. Select comparators on separate pilot data or in advance, not as the best/worst observed result on the confirmatory sample. Where multiple comparators are required, report each contrast and simultaneous uncertainty rather than taking an uncorrected post-hoc maximum.

The sign of each Delta matters: positive = beneficial collective effect; zero = no measured benefit; negative = collective impairment. In a finite experiment distinguish evidence of impairment, evidence of practical equivalence, and failure to resolve the sign. Predefine a practically meaningful margin epsilon for each outcome and use uncertainty intervals/randomization inference consistent with paired tasks. A material gain claim requires evidence beyond epsilon, not merely a small favorable point estimate.

## 4. Examples and counterexamples

Illustrative numbers only (not empirical findings):

- An individual scores 60%; independent candidates + synthesis score 80%; an interacting ensemble scores 80%. There is aggregation gain but no measured interaction gain.
- Same individual and independent ensemble, interacting ensemble scores 90%. Interaction gain is +10 percentage points; whether this is resource-adjusted or robust depends on the controls. If a budget-matched single model scores 95%, group interaction helped without surpassing that individual strategy.
- An individual scores 60%; independent ensemble scores 80%; interacting ensemble scores 65%. Group performance exceeds the single-model reference, yet interaction impaired it by 15 points.
- Suppose independent unbiased bits A and B are split so each participant sees only one; goal Y = A xor B. Any single participant guessing Y has at most 50% expected accuracy; a protocol communicating both bits to a capable solver achieves 100%. This demonstrates an information-integration advantage over isolated agents. A centralized solver given A and B also attains 100%, so it does not establish a distributed computational advantage or a uniquely emergent new reasoning ability.
- A team submits a useful novel algorithm, but the same algorithm was already present in one round-1 response. This may be good selection, not evidence that interaction generated the idea.

Potential new capacity: define a task family where independent controls fall below a prespecified competence threshold and communicating systems reliably exceed it. This qualitative threshold crossing is stronger evidence than mere average gain, but is still bounded by the comparator and task family. Check whether aggregation, access to additional information, or extra compute explains it.

## 5. Communication as mechanism

To study rather than assume emergence, model an agent output as a function of task context, permitted local information and messages admitted by the graph. In a synchronous setting, no output in round t may affect another output in that same round; in asynchronous experiments record exact causal ordering.

Ablate edges, change routing and bandwidth, permute identities, inject controlled false and true claims, and allocate complementary information randomly. These interventions let us study how the graph affects the distribution of final outcomes and error propagation.

Information integration and reduction in uncertainty are candidate mechanisms, not equivalent definitions of intelligence: a high-information message can be irrelevant, misleading or impossible to exploit; an agent may improve by discarding information. Similarly, consensus, disagreement, novelty, and speed are process observables rather than proxies guaranteed to correlate with goal achievement.

In distributed-information tasks compare equal *initial* total information and record its allocation. Peer information access is an intended mediator of exchange, not a nuisance covariate to simply regress away. A centralized union-information control answers a distinct question. In shared-information tasks, independent agents start with the same task and can generate complementary inferences.

## 6. Implications for the experimental programme

Each experiment should specify:

1. The system boundary and agent/aggregator roles; model labels are not psychological types.
2. The task distribution and objective(s); the evaluator and measurement reliability.
3. The topology, information allocation, allowable tools and budget.
4. The primary comparator(s) and causal contrast(s), chosen before confirmatory outputs.
5. Meaningful effect sizes, uncertainty, paired/block design, and explicit failure outcomes.
6. The limits of generalization. In particular, a Turing-style behavioral indistinguishability measure is not a general measure of intelligence; novelty is not usefulness; an SEO outcome is conditional on the external environment.

E001 supplies an exact correctness benchmark and primary call-matched topology contrasts. E007 expands across writing, commercial outcomes, formal reasoning, human-likeness, discovery, calibration, execution, distributed information and coordination. Compare task-family profiles instead of summing unlike scores. Record negative results and refine the theory accordingly.

## 7. Open questions

- Can we characterize problem classes in which richer communication raises or lowers attainable capacity under bounded resources?
- Can we identify sufficient or necessary conditions for positive interaction gains in restricted formal models?
- Does optimal topology depend on the correlation and complementarity of agents' errors or information?
- Is there a reproducible general collective-performance factor, independent of individual capability and compute, across the selected domains?
- When does distributed coordination matter beyond information pooling and candidate selection?
- Can the limits of collective performance be bounded by communication complexity, computational complexity or information-theoretic constraints?

## 8. Relation to prior work

The above is a proposed operational framework, not a claim that collective intelligence has not been defined previously.

- Thomas W. Malone and Michael S. Bernstein (eds.), *Handbook of Collective Intelligence*, MIT Press, 2015. [Publisher](https://mitpress.mit.edu/9780262545846/handbook-of-collective-intelligence/). Broad account encompassing collectives of people and computers.
- MIT Center for Collective Intelligence, [About](https://cci.mit.edu/about/). Uses a goal-oriented account of intelligence, compatible with measuring goal achievement in specified environments.
- Anita W. Woolley, Christopher F. Chabris, Alex Pentland, Nada Hashmi and Thomas W. Malone, "Evidence for a collective intelligence factor in the performance of human groups," *Science* 330 (2010), 686–688, [doi:10.1126/science.1193147](https://doi.org/10.1126/science.1193147). Reports evidence of a general factor across human-group tasks; analogous existence for interacting LLMs is open, not established by that study.
- Thomas W. Malone and Anita Williams Woolley, "Collective Intelligence," in *The Cambridge Handbook of Intelligence* (2020), 780–801, [doi:10.1017/9781108770422.033](https://doi.org/10.1017/9781108770422.033). Distinguishes specialized and general group intelligence and examines task, membership and group processes.

See also the repository's [initial literature map](related-work.md) for model-debate and topology papers. A fuller related-work review, including aggregation, communication complexity, distributed cognition, and formal definitions/measurement of intelligence, is required before asserting novelty.

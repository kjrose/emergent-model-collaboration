# E001 — Effect of communication topology on collaborative reasoning

Status: draft pilot protocol (not yet preregistered). No live model results collected.

## Motivation and hypothesis

Independent generation offers diverse candidate answers without feedback. Communication can correct errors, but it can also spread them. We hypothesise that the message exposure graph changes the balance between these effects.

Primary hypothesis (H1): final objectively scored success differs between independent revision, directed-ring exchange and all-to-all exchange under a fixed number of calls.

Secondary hypotheses:
- H2: correct incoming witnesses increase the chance of a previously incorrect participant finding an optimum.
- H3: incorrect incoming witnesses can degrade an initially correct answer.
- H4: benefits depend on model composition and task difficulty.

H1 is a difference hypothesis, not a guaranteed improvement. H2/H3 are descriptive process analyses until exposure is experimentally manipulated.

## Units and design

A task instance is the initial unit of blocking. Each block runs all three conditions with the same task, model set and fixed synthesizer; randomise condition order and agent-slot assignments. Rotate the directed-ring orientation by permuting slots. Use independent fresh chats per call, rather than inheriting opaque conversation state. Keep web and API surfaces in separate strata.

For the exploratory pilot, use 12 newly generated graphs, 3 conditions, 3 agent slots, 2 rounds and 1 synthesis. This requires 252 model calls if completed as designed. A smaller dry run of 1-3 instances is for workflow validation only, not inference. Record the chosen seed and graph density and commit a protocol hash before collection. Keep the task corpus and key private until completed; do not reuse pilot instances for confirmatory analysis.

For the initial pilot use maximum independent set problems with 12-18 vertices and varying pre-specified densities. Choose and freeze difficulty strata before running. Add additional task families later; do not generalise from one synthetic benchmark.

## Schedule

1. Round 1: each of A, B, C receives the same task independently.
2. Freeze all outputs.
3. Round 2: each agent receives its own first answer and, according to condition, zero, one or two peers' first answers. No second-round output is visible to another second-round participant.
4. Final synthesis: fixed model receives three anonymously labelled second-round answers and the task.
5. Exact scoring: validate each response and check optimal cardinality against the withheld solver key.

All participants get the same task format and round-specific instructions except for exposure. Model/provider identities are not disclosed through the harness; answers may nevertheless leak identity stylistically or explicitly. Log such leakage.

## Budget controls

Call count is identical (7). Give all agents a common output token ceiling if available through the surface. Record actual input/output tokens, elapsed time, reasoning effort and cost when exposed; use null when unavailable. All-to-all has greater input volume; do not describe this study as token-matched. A separate cost-matched experiment and single-model baseline are required before claiming efficiency gains.

Supplementary controls: one-shot single model; independent homogeneous ensemble; homogeneous ring; best single model under equivalent available inference budget; no-synthesis objective selection where appropriate.

## Model/version metadata

Record visible model label, provider, surface, date/time, session context, tool access, known sampling/reasoning configuration, and deviations. API version as advertised if available. Browser-side hidden prompts, routing and model snapshots may be unknown. Never invent precision. If a provider changes model/availability during a block, flag the affected block and report it separately.

## Primary and secondary metrics

Primary: final synthesizer's exact optimal-valid witness rate, paired by task across conditions. Invalid responses remain failures in intention-to-observe reporting; also report validity separately.

Secondary:
- Per-agent initial and revised optimality, cardinality gap and witness validity.
- Correction: initially non-optimal → optimal after revision.
- Regression: initially optimal → non-optimal.
- Final answer agreement, with graph witness multiplicity distinguished from true disagreement on optimality.
- Candidate set diversity and overlap (Jaccard similarities, descriptive).
- Latency, tokens and cost where measured; missingness by surface and condition.

## Analysis and stopping

Freeze condition assignments and the number of blocks in advance. Report all completed and incomplete trials, retry rules, exclusion reasons and protocol deviations. Do not selectively regenerate bad answers. Report paired risk differences with uncertainty clustered at task level; pilot results are exploratory, not powered confirmatory inference. Use a subsequent preregistration and appropriate sample-size planning based on pilot variability. Account for repeated comparisons and model versions. Treat judge/synthesis behaviour as part of the protocol, not objective truth.

## Disconfirmation / interpretation

No difference is a valid result. Communication may help, hurt, or have heterogeneous effects. Quality improvements might be explained by increased information exposure or particular synthesizer behaviour. A null result on a graph task does not resolve the broader question of collaborative quality.

## Materials

Manual controller: `interaction_lab/protocol.py`; exact graph solver and scorer: `interaction_lab/tasks.py`, `interaction_lab/scoring.py`. The CLI records observed public inputs/outputs with hashes. It does not automatically contact any model and does not collect private chain-of-thought.

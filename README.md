# Emergent Model Collaboration

**An empirical research programme on communication topology, model diversity, and the dynamics of interacting language models.**

Status: research scaffolding and pilot harness; no empirical results yet.

## Motivation

Language models are increasingly used not only as individual assistants but as participants in deliberative systems. A researcher can ask multiple model families to work independently, exchange their answers, challenge one another, revise positions, and produce a collective judgement.

A striking informal observation is that the interaction can feel different from any single assistant working alone. That observation is a motivation, not evidence of consciousness, stable personalities, or superior collective intelligence. Our aim is to turn it into falsifiable, reproducible hypotheses.

The essential question is whether the structure of communication and the composition of a group change outcomes after controlling for model capabilities, extra inference, task selection, prompt wording, and evaluation.

## Research directions

| ID | Question | Status |
|---|---|---|
| E001 | Does a directed ring or all-to-all discussion improve performance over independent revision with the same calls? | Draft protocol; runnable manual harness |
| E002 | Does heterogeneous model composition outperform homogeneous groups at comparable budgets? | Proposed |
| E003 | Does introducing a fresh model late in an established conversation improve error correction or merely disrupt consensus? | Proposed |
| E004 | Does disclosure of model identity change deference, conformity or useful dissent? | Proposed |
| E005 | Does communication propagate correct claims differently from incorrect ones? | Proposed |
| E006 | When does structured criticism outperform free-form collaboration on complex work? | Proposed |

See [protocol E001](protocols/E001-topology-pilot.md), [research roadmap](docs/research-roadmap.md), [data and evaluation](docs/data-and-evaluation.md), and [related work](docs/related-work.md).

## Initial experiment: three models, two rounds

Every condition uses three agent slots (A, B, C), two model calls per slot, and one fixed synthesis call. All initial responses are collected independently; second-round exposure differs:

| Condition | What a participant receives in round 2 |
|---|---|
| Independent revision | Its own previous answer only |
| Directed ring | Its own answer and one neighbour's answer |
| All-to-all | Its own answer and both peers' answers |

The final synthesizer receives all three second-round answers under anonymous labels. The experiment records each public output and the exact input it received. Correctness is scored with an independent graph-theoretic oracle, not another language model's judgement.

This is call-matched, **not yet token- or dollar-matched**. Information exposure itself changes input length; this is a limitation to quantify. Single-call and cost-matched controls are planned as supplementary experiments.

## Run the pilot without API keys

Python 3.10+; standard library only. From the repository root:

```sh
python -m unittest discover -s tests -v
python -m interaction_lab generate --seed 42 --count 12 --vertices 12 --out runs/pilot-42

python -m interaction_lab init-trial \
  --tasks runs/pilot-42/tasks.jsonl \
  --task mis-42-001 --condition ring \
  --models ChatGPT Claude Grok --synthesizer "fixed review model" \
  --trial-id pilot-001-ring --out runs/pilot-001-ring.json
python -m interaction_lab next runs/pilot-001-ring.json
```

Open the indicated model in a fresh chat with personalisation, tool access and model settings controlled as far as the interface permits. Submit only the emitted prompt. Copy the visible response verbatim into a local response text file. Record the observed model/settings separately:

```json
{
  "surface": "web",
  "observed_model": "exact visible model label, or unknown",
  "session": "fresh",
  "settings": {"reasoning_effort": "unknown", "tools": "disabled if available"},
  "latency_seconds": null,
  "input_tokens": null,
  "output_tokens": null,
  "notes": "Record any uncontrolled context or unexpected tool use."
}
```

```sh
python -m interaction_lab record runs/pilot-001-ring.json \
  --step-id r1-A --response-file runs/response.txt \
  --metadata-file runs/metadata.json
# Repeat next -> submit -> record until trial complete (7 calls).
python -m interaction_lab score runs/pilot-001-ring.json \
  --keys runs/pilot-42/keys.jsonl
```

The task generator produces new synthetic maximum independent set instances and a **separate** answer-key file. The scorer checks that a proposed vertex set is independent and compares its cardinality to the exact solution. No answer key is sent to models. Never commit holdout tasks, answer keys, or unreviewed raw transcripts before collection.

The manual controller puts the human in control of provider interactions. API adapters may later offer a separate, reproducible execution surface; web and API trials must not be presumed interchangeable.

## Repository map

- `interaction_lab/` — task generation, deterministic exposure scheduling, local response logging, exact scoring and a CLI.
- `tests/` — tests for graph oracle, reproducibility, isolation, message routing and scoring.
- `protocols/` — experiment protocols and pre-registration template.
- `docs/` — roadmap, benchmark/evaluation strategy, related work and governance.
- `experiments/` — reviewed run manifests and aggregate results as the project progresses.
- `runs/` — ignored local trial data, answer keys and unreviewed transcripts.

## Scientific commitments

- Register hypotheses, conditions, exclusion criteria, metrics and analysis before confirmatory runs.
- Compare to independent and homogeneous controls, not just single weak baselines.
- Blind evaluators to condition and model identity where feasible; use objective oracles whenever available.
- Track uncertainty, costs, failures and model/version changes.
- Publish negative results. A beneficial emergent effect is not assumed.
- Do not infer internal beliefs, intentions, or cognitive mechanisms directly from conversational style.
- Keep private conversations and provider secrets out of the public repository. Use authorised access only; do not collect hidden reasoning or circumvent provider restrictions.

## Contributing

Start with the [research roadmap](docs/research-roadmap.md) and [experiment template](protocols/TEMPLATE.md). New experiments should clearly distinguish observations, hypotheses, evidence and limitations. Code and public-data licensing will be decided explicitly before broader distribution.

This repository is a starting point, not a claim of novelty or an announcement of research findings.

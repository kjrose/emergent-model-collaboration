# Data, evaluation and governance

## Trial record

The initial JSON schema records schema/protocol version, trial ID, condition, task payload and hash, agent model labels, synthesizer, timestamps and ordered steps. Each step stores exact prompt, prompt hash, source step IDs, raw visible response, response hash and observed metadata. Later adapters should preserve this structure, plus provider request IDs if safe and relevant.

Hashes support integrity checks and reproducibility; they do not prove an operator's browser context or establish tamper-proof provenance. Do not claim that model labels reveal an immutable backend snapshot.

## Critical measurement distinctions

- **Unit of replication:** independent tasks and trials, not individual messages from the same trial.
- **Model-facing context:** exact visible input vs undisclosed provider prompt/state.
- **Answer quality:** objective validity and optimality first; subjective assessments are separate.
- **Consensus:** agreement is not truth. Multiple distinct correct witnesses may exist.
- **Resource cost:** calls, token volume, dollars, time and operational effort are different measures.
- **Exposure:** what was actually transmitted to a model; do not infer reading or internal reasoning from it.
- **Missing data:** null, not guessed. Report failures and inaccessible models.

## Experimental hygiene

Use fresh accounts/sessions or controlled API calls where practical; disable memory, browsing, tools and personalisation when possible. Separate unavoidable uncontrolled surfaces. Do not paste personal conversations, secrets or answer keys into providers. For public results, sanitise transcript exports and remove identifying personal data and account IDs; publish only what you are authorised to redistribute.

A manually copied output is a public answer, not hidden chain-of-thought. Do not try to extract private reasoning, bypass restrictions, automate unsupported access, or upload credentials. Respect provider terms and budget/usage limits.

## Evaluation expansion

Start with deterministic graph oracles. Later add synthetic satisfiability puzzles, code with private tests, and document/spec tasks with blinded rubrics. For subjective evaluation use more than one blinded evaluator, including human/expert adjudication where practical. Calibrate agreement and report any LLM-as-judge family bias. Never use the same model's self-assessment as the sole correctness measure.

## Reports and retention

Store run manifests (code commit, protocol hash, collection dates, model labels, task seeds after release and deviations), aggregate metrics, analysis scripts, and redacted/redistributable evidence. Keep original local records separate and backed up; version corrections rather than silently rewriting them. Publish null and negative results.

No license decision has been made yet. Do not assume public visibility grants unrestricted reuse.

# Deep-research providers

This Mech supports three first-class deep-research lanes:

- `openscientist` through `deep-research-client`;
- `codex` through the native `codex exec` contract in
  `scripts/deep_research_contract.py`;
- `rosalind` (OpenAI GPT-Rosalind) through `deep-research-client`'s `openai`
  provider with an explicit model id.

The default sweep provider, `edison` (`falcon`), is documented in
`.claude/skills/research-causal-graphs/SKILL.md`.

Codex is intentionally not routed through the client's `cyberian` adapter.
The native command explicitly enables web search, runs ephemerally in a
read-only sandbox, requires a JSON-schema response, validates report length and
distinct HTTP(S) sources, and publishes atomically only after validation.

## Credentials

Codex uses the local Codex CLI login. Run `codex login status`; no API key is
stored in this repository.

OpenScientist requires:

```bash
export OPENSCIENTIST_API_KEY='name:secret'
# Optional; this is the default:
export OPENSCIENTIST_URL='https://www.openscientist.io'
```

The `name:secret` shape is required by the fleet contract. Never commit either
value or print it in logs.

GPT-Rosalind requires an OpenAI API key for an organisation admitted to
OpenAI's trusted-access program for the model, under the dedicated name:

```bash
export ROSALIND_API_KEY='...'   # the ONLY credential this lane reads
# Optional; defaults to the id in scripts/research_trait.py:
export ROSALIND_MODEL='gpt-rosalind'
```

Set `ROSALIND_API_KEY` even when it is the same string as your
`OPENAI_API_KEY`. A general-purpose OpenAI key proves nothing about org-level
access to the model, so the lane does not read it: `research_env()` copies
the dedicated key over `OPENAI_API_KEY` for the child process and, when the
dedicated key is absent, removes any `OPENAI_API_KEY` from the child's
environment rather than let it take the call (#641). The key is never written
by TraitMech tooling.

The sweep gives its wrapper the selected provider key. The Rosalind wrapper
receives the dedicated name above and passes its value to the client as
`OPENAI_API_KEY`. Its model-list check and research client both use the
dedicated key's account defaults, including when the shell sets an organization
or project for ordinary OpenAI. For ordinary OpenAI, `--api-key-env NAME`
selects the single credential passed to the client. An unset variable or one
registered to another provider produces a configuration error before launch.

## GPT-Rosalind lane

`rosalind` is a TraitMech provider name, not a `deep-research-client` provider.
`scripts/research_trait.py` resolves the aliases `gpt-rosalind` and
`gpt_rosalind` to it, writes the report to
`research/traits/<category>/<slug>-deep-research-rosalind.md`, and invokes the
client as `--provider openai --model <ROSALIND_MODEL>`. The report namespace is
kept separate from `-deep-research-openai.md` on purpose: an o3-deep-research
report and a GPT-Rosalind report are different evidence and must never satisfy
each other's resume check in `scripts/run_trait_graph_audit.py`.

What the lane exposes is what the client's `openai` provider exposes: one
Responses API call with web search enabled, the prompt template rendered from
the trait record, and a markdown answer. It carries no code-execution or
database tools, so treat its citations exactly like Falcon's: resolve every
DOI before curating from it.

Two reports in the `rosalind` namespace predate the lane. They were pasted in
by the maintainer from a GPT-Rosalind session and declare
`pipeline_run: false` in their front matter. That flag, parsed as YAML by
`research_trait.is_pipeline_report()`, is what keeps them out of the sweep's
resume check and orphan gate, out of the rendered pages, and safe from being
overwritten: the sweep sets such targets aside with their own count, and
`research_trait.py` refuses to replace any existing report without `--force`
(#638). Do not remove the flag, and do not write it on a report the pipeline
produced.

Launch a Rosalind sweep through `just trait-graph-sweep --provider rosalind`,
not a bare `uv run`: only `just` loads `.env`, which is where
`ROSALIND_API_KEY` and any `ROSALIND_MODEL` override live (#644).

`scripts/deep_research_contract.py` is vendored and cannot carry a Rosalind
canary, so the lane has its own: `scripts/research_rosalind_canary.py`.

## Canary sequence

Run the non-billing checks first:

```bash
just deep-research-canary codex
just deep-research-canary openscientist
just rosalind-canary
```

The Codex canary verifies CLI authentication and support for native web search,
output schema, and last-message capture. The OpenScientist canary validates the
credential shape and confirms that `deep-research-client providers` discovers
the provider. It does not submit a hosted job.

The Rosalind canary lists the models visible to the credential. By default,
an unlisted model stops the check. If you see a different Rosalind ID, check
`ROSALIND_MODEL`. An absent ID alone cannot establish whether you have access.
Only if access is independently confirmed, use `just rosalind-canary --allow-unlisted`
to continue with a warning and check whether the client discovers the provider.

The canary sends no research request. Only a real run can confirm that the
model accepts the developer message and `web_search_preview` tool (#645).

Before any batch or paid run, execute one real target, inspect the report and
its cited sources, and only then authorize a bounded batch. Research artifacts
are curator inputs; they never update records automatically.

## Canonical pin

`scripts/deep_research_contract.py` is vendored byte-for-byte from the
canonical `CultureBotAI/culturebotai-claw` artifact. Fleet-governed Mechs pin
it through `scripts/.vendored_canon_ref`; repositories outside that manifest
use `scripts/.deep_research_contract_ref`. Do not let local copies evolve
independently.

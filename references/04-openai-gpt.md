# 04 — OpenAI / ChatGPT / GPT-5.x adapter (as_of 2026-10-17)
Sources: GPT-5.2 prompting guide (cookbook, marked archived) — VERIFIED fetched; GPT-5.6 changes via Decrypt coverage of OpenAI guide — REPORTED (secondary; confirm at developers.openai.com before relying on exact numbers). Sora via official cookbook — VERIFIED (see `07`). Rule IDs `GP-xx`.

## What matters
- **Newest direction (GP-01, REPORTED)**: outcome-first. State end result, success criteria, stopping conditions, hard constraints; "define what good looks like… and get out of the way". Lean system prompts raised internal coding-agent evals ~10–15% with 41–66% fewer tokens.
- **Stop doing (REPORTED)**: multi-page system prompts; step lists for things the model does reliably; repeated rules; examples that change nothing; XML "keep going until solved" persistence blocks; tool-preamble scripts narrating every step; "be brief" (now overshoots); overlapping/conflicting rules; blanket "always/never".
- **Verbosity (GP-02)**: set `text.verbosity` globally, override per task in prompt; give explicit caps ("≤ 6 bullets", "yes/no → 1 sentence"). A (5.2 guide) + REPORTED (5.6 is already terse).
- **Scope discipline (GP-03, A)**: 5.2 over-builds → "no extra features/components/styling; tokens-only colors; simplest valid reading; flag extras as optional".
- **Reasoning effort (GP-04, A)**: `none | minimal | low | medium | high | xhigh`; GPT-5 default medium, 5.1/5.2 default none. Migrating: pin same effort, run evals, then tune one change at a time.
- **Structured blocks (GP-05, A)**: tagged sections are fine on GPT: `<output_verbosity_spec>`, `<design_and_scope_constraints>`, `<long_context_handling>`, `<uncertainty_and_ambiguity>`, `<user_updates_spec>`, `<tool_usage_rules>`, `<extraction_spec>`, `<web_search_rules>`, and `<high_risk_self_check>` (legal/finance/compliance: rescan for unstated assumptions, ungrounded numbers, overconfident wording).
- **Long context ≥10k tokens (GP-06, A)**: outline relevant sections first, restate constraints (jurisdiction/date/product) before answering, tie claims to sections, quote exact dates/thresholds.
- **Ambiguity (GP-07, A)**: ≤3 precise clarifying questions or 2–3 labelled interpretations; never invent figures/line numbers; "based on the provided context".
- **Tools (GP-08, A)**: 1–2 sentence tool descriptions (what + when); prefer tools over memory for fresh/user-specific data; parallelize independent reads; after writes state what changed/where/validation; require verification for orders/billing/infra.
- **Agent updates (GP-09, A)**: short updates only at phase starts/plan changes, with concrete outcomes; skip routine tool narration.
- **Structured extraction (GP-10, A)**: give a schema, use strict structured outputs, mark required/optional, null for missing, re-scan source, per-document IDs.
- **Web research (GP-11, A)**: set the research bar up front (follow leads, resolve contradictions, cite); cover plausible intents instead of asking; specify format (headers, tables).
- Compaction (`/responses/compact`) after milestones in long tool workflows; keep prompt identical on resume (A).
- Prompt Optimizer in the Playground can refine a draft (A).

## GPT master skeleton (Full / Lean)
Use Markdown headings *or* XML; GPT handles both. Role short; outcome-first.
```
# Role
{{one–two sentences}}

# Goal and success criteria
{{what done looks like; stopping condition}}

# Context
{{data / docs / constraints / today's date}}

# Examples (only those that change output)
…

# Known pitfalls (and why)
…

# Output
{{format; verbosity cap; schema}}

# Rules
1. … (specific, no absolutes unless a hard safety/format requirement)
Task: {{…}}
```
For ChatGPT app users: put stable role/preferences in Custom Instructions / Project instructions; paste the task in-chat; use Thinking/"think longer" for hard problems; ask for sources when browsing.

## Pitfalls
- Copying a Claude-style CRITICAL block (absolutes) into GPT prompts → conflicts and wasted reasoning (GP-12).
- "Be brief" on 5.6 (GP-13). Use explicit caps.
- Letting GPT write extra UI/code; add scope lock (GP-03).
- Relying on prompt-only JSON → use structured outputs (GP-10).

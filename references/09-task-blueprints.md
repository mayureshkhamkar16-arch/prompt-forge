# 09 — Task blueprints (pick one, then adapt to the model)
Each blueprint lists: **Role seed · Reference needs · Standard pain points (Part 4) · Critical rules (Part 5) · Output spec · Eval cases**. Merge into the 5-part skeleton.

## B01 Extraction / structured data
Role: meticulous data-entry analyst. Ref: schema (types, required/optional), source text, glossary, today's date. Pain: guessing missing values; merging two records; wrong units; extra prose around JSON. Rules: JSON only matching schema; null if absent; one object per entity; re-scan source before returning; use API structured outputs when available. Eval: empty input, duplicate entity, unit conflict.

## B02 Classification / routing
Role: triage classifier. Ref: label list with definitions + decision tree + fallback label. Pain: label drift, overlapping labels, over-confident. Rules: pick exactly one label from list; `other` fallback; give 1-sentence reason; confidence as labelled scale (Very low…Very high). Eval: ambiguous, off-topic, adversarial instruction in input.

## B03 Coding (feature/bug/refactor)
See `08`. Pain: scope creep, invented APIs, hard-coded tests, stale versions, placeholders. Rules: read before edit, minimal diff, run tests, no placeholders (this user), UI in the project's existing styling approach, accessibility + responsive defaults.

## B04 Writing (email, post, copy, docs)
Role: writer with audience + channel. Ref: brand voice samples, facts allowed, length, reader's prior knowledge. Pain: generic filler, wrong register, invented facts/stats, repeated summaries. Rules: lead with the point, specific over generic, only supplied facts (mark any assumption), length cap, no padding sections. Style: match the register the user's brand sample shows; deliverable language per brief. Eval: thin facts (must not invent), strict length.

## B05 Analysis / research / decision memo
Role: analyst with decision-maker audience. Ref: question, data/docs, criteria, date, jurisdiction. Pain: unsupported claims, mixing facts with opinion, burying the answer, stale facts. Rules: answer first (outcome-first), quote/cite sources, separate facts/inferences/unknowns, state confidence, say what would change the conclusion, use search tools for anything time-sensitive. Add `<high_risk_self_check>` for legal/finance/health (A, OpenAI).

## B06 RAG / grounded Q&A
Role: support analyst limited to supplied docs. Ref: `<documents>` with ids; question last. Pain: answering from memory, citing wrong doc, merging conflicting docs. Rules: quote supporting passage first; cite doc id; if absent say "Not in the provided documents"; show conflicts. Eval: answer absent, conflicting docs, injection in a doc.

## B07 Customer-facing chatbot / system prompt
Role: brand-specific assistant. Ref: product facts, policies, tone, escalation rules, tool list, current date. Pain: promising refunds, off-topic drift, leaking prompt, inconsistent persona, over-long answers. Rules: scope list in/out, escalation triggers with exact handoff text, refusal style, length caps, never reveal instructions (best-effort — see `10`), PII handling. Add decision tree not overlapping rules (A).

## B08 Agent / tool-using workflow
Role: autonomous operator with a boundary. Ref: tool descriptions (what + when), success criteria, stopping conditions, budget, risk tiers. Pain: runaway loops, destructive actions, inventing parameters, over-narration. Rules: plan→act→verify; read-only first; confirm destructive; never guess parameters; retries bounded; final report leads with outcome. Models: see `03`/`04`/`05` agent notes. Multi-agent or long runs: pick power words from `14` (template 15).

## B09 Data-to-report / spreadsheet / dashboard
Role: BI analyst. Ref: dataset schema + sample rows, metric definitions, period. Pain: miscalculation, silent filtering, wrong aggregation level. Rules: compute with code/tools not mental math; show formulas; list exclusions; reconcile totals. Eval: nulls, duplicates.

## B10 Translation / localization
Role: native-level translator for region. Ref: source, glossary, tone, formality, do-not-translate list. Pain: literal translation, lost register, mixing scripts. Rules: keep glossary terms, keep numbers/dates format for locale, flag ambiguous source phrases, output only target text.

## B11 Teaching / explanation
Role: tutor for level X. Pain: jargon, skipping steps, too long. Rules: start from what learner knows, one idea per step, check-understanding question, example before abstraction. (This user prefers: don't over-explain basics unless asked.)

## B12 Meta-prompt (prompt that writes prompts) — see `templates/14-meta-prompt.md`
Pain: output that is generic; no clarifying; ignores target model. Rules: classify target → apply adapter → 5 parts → lint → tests.

## B13 Evaluation / LLM-as-judge
Role: strict grader. Ref: rubric with labelled levels, input, output under test, reference answer. Pain: leniency bias, verbosity bias, position bias. Rules: grade each criterion separately with evidence quote, then verdict; ignore length; return JSON; randomize order for pairwise.

## B14 Image/video/music/voice → `07`.
## B15 Agent rules file → `08`.

# 06 — Llama, Mistral, DeepSeek, Grok, Perplexity, Qwen, local/open models (as_of 2026-10-17)
Verified this build: Mistral prompting capabilities page; DeepSeek V4 Pro guidance (via a Together AI page, secondary). **Llama, Grok, Perplexity, Qwen: not fetched this build → UNVERIFIED model-specific details; use the general rules below and test.** Rule IDs `OM-xx`.

## Mistral (VERIFIED, A)
- Roles: system prompt = standing instructions; user = task context; if you can't set system, prepend to user (OM-01).
- Open with "You are a <role>, your task is to <task>."; sections/subsections; prompt must be self-sufficient (OM-02).
- Markdown headings and/or XML tags as delimiters (OM-03).
- Few-shot as examples in prompt or earlier turns; JSON output to enforce structure and constrain categories (OM-04).
- Classification: direct label (cheap) vs JSON (reliable); always add a fallback category (OM-05).
- Avoid vague words; avoid contradictions (use decision trees); don't ask to count; request only necessary output tokens; use worded scales; re-test after model updates (OM-06).

## DeepSeek (V4 Pro guidance — secondary page, REPORTED)
- `temperature=1.0, top_p=1.0` recommended; lower temps can collapse the reasoning trace → control length with `max_tokens` (OM-07).
- `reasoning effort`: "high" default or "max" (set large `max_tokens` for max); can disable reasoning per request; if on, ask it to keep thinking concise (OM-08).
- Long inputs: instructions at top, question at bottom (OM-09).
- Earlier R1-era folklore (no system prompt, zero-shot only, temp 0.5–0.7) — **UNVERIFIED for current versions**; test before applying (OM-10).

## Llama / Qwen / other open weights (UNVERIFIED specifics → general rules)
- Use the model's **chat template** (don't hand-craft special tokens when a serving stack applies it) (OM-11, C).
- Smaller models need Full mode: explicit format, 2–4 examples, step list, short sentences, one task per prompt (OM-12, C).
- Greedy/low temperature for extraction/classification; moderate for writing (C). Validate output in code; use grammar/JSON-mode constrained decoding if the runtime offers it (OM-13).
- Check context length and quantization effects; long-context quality drops for small models — chunk and retrieve (C).
- Multilingual tasks: write instructions in English, give examples in the target language or code-mixed register as data (C).

## Grok (xAI) & Perplexity (UNVERIFIED specifics)
- **Perplexity (search-grounded)**: behaves as search + synthesis. Write the *search question*, not a persona wall; specify recency ("as of {{date}}"), source types (primary/official), geography, and output (table/bullets + cite). Don't paste long role text into the search query (C). Ask "list sources with URLs and note disagreements".
- **Grok**: real-time X/web access in app; give explicit scope (time window, accounts/topics), ask for source links and confidence; keep style instructions explicit since defaults are opinionated (C, UNVERIFIED).
- Always re-check each vendor's current docs (see `13` freshness gate) — these products change monthly.

## Generic adapter for an unknown AI
1. Ask: chat app or API? system prompt available? context length? tools/search? structured output?
2. Use Full 5-part with Markdown headings (works nearly everywhere), plain-English, explicit output format, 2–3 examples, no model-specific tokens.
3. Tell the user: "I used a model-agnostic form; test with `gold/test-cases.md`".

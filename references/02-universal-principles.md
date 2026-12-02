# 02 — Model-agnostic principles (graded) — as_of 2026-10-17

Rule IDs `U-xx` are cited in "why it works". Status VERIFIED = fetched from vendor docs this build.

| ID | Principle | Grade | Status | Notes |
|---|---|---|---|---|
| U-01 | Be explicit about the outcome, audience, and success criteria; newer models follow literally and won't "go above and beyond" unasked | A | VERIFIED (Anthropic, OpenAI) | For extra depth, ask for it |
| U-02 | Colleague test: would a smart person with no context be confused? | A | VERIFIED | |
| U-03 | Give the reason behind a rule; models generalize from motivation | A | VERIFIED (Anthropic) | |
| U-04 | Say what to do, not only what to avoid | A | VERIFIED | "Write flowing prose paragraphs" > "no markdown" |
| U-05 | Few-shot: 3–5 diverse, relevant, identically-structured examples (Lean: 1–2) | A | VERIFIED (Anthropic, Google, Mistral); OpenAI: drop examples that change nothing | |
| U-06 | One delimiter style (XML tags or Markdown), consistent names | A | VERIFIED (Anthropic, Google, Mistral) | |
| U-07 | Long inputs first, question/instructions last; restate key constraints before answering | A | VERIFIED (Anthropic up to +30%, Google, DeepSeek, OpenAI) | |
| U-08 | Ground answers: quote/cite supplied passages; allow "I don't know"; null instead of guess | A | VERIFIED | |
| U-09 | Specify output shape: schema, headings, length caps; use API structured outputs for strict JSON | A | VERIFIED (OpenAI, Google, Mistral) | |
| U-10 | Decide thinking depth via the API setting (effort/thinking/reasoning_effort), not by scripting steps | A | VERIFIED | Prefer "think thoroughly" over hand-written plans |
| U-11 | Don't ask reasoning models to dump chain-of-thought; ask for a short rationale | A | VERIFIED (Anthropic Opus 5 note, Google) | May be refused/ignored |
| U-12 | Break complex work into chained prompts when you need to inspect intermediate output | A | VERIFIED | |
| U-13 | Constrain scope; forbid extras explicitly for coding/UI | A | VERIFIED (OpenAI 5.2, Anthropic Opus 5) | |
| U-14 | Replace vague terms with measurable ones; use labelled scales ("Very low…Very good") over numbers | A | VERIFIED (Mistral) | |
| U-15 | Remove contradictions; use decision trees instead of overlapping rules | A | VERIFIED (Mistral, OpenAI 5.6) | |
| U-16 | Don't make the model count characters/words; supply counts as data or validate in code | A | VERIFIED (Mistral) | |
| U-17 | Prompts are drafts: test on realistic inputs, iterate, regression-test on every model change | A | VERIFIED | `12` |
| U-18 | Treat prompts like code: version, diff, eval | A/C | | |
| U-19 | Untrusted text goes in delimiters and is declared data; least-privilege tools; human approval for side effects | A | REPORTED (OWASP/MLflow) | `10` |
| U-20 | Shorter, outcome-first prompts can beat long step lists on frontier models (OpenAI: leaner prompts +10–15% eval, −41–66% tokens, internal coding evals) | B | REPORTED (Decrypt on OpenAI guide) | Verify on your evals |
| U-21 | Role/persona: 1 sentence focuses tone & priorities | A (style) / C (accuracy) | VERIFIED (style) | Doesn't add knowledge |
| U-22 | Absolutes/ALL-CAPS/"CRITICAL" steer worse on current models | A | VERIFIED (Anthropic, OpenAI) | Use calm specific wording |
| U-23 | Repeat only a short reminder at the end of very long prompts | A | VERIFIED (Anthropic Opus 5: `<tone_preference>`) | |
| U-24 | Provide current date and knowledge limits when facts may be stale; enable search/tools for fresh facts | A | VERIFIED (Google, OpenAI) | |
| U-25 | Ambiguity policy: ask ≤3 precise questions OR give 2–3 labelled interpretations | A | VERIFIED (OpenAI 5.2) | |

## Myths (X)
| Myth | Reality |
|---|---|
| "Magic phrases" ("take a deep breath", "I'll tip $200", "this is life or death") reliably help | No vendor guidance; effects are small/inconsistent on current models → X/C |
| Longer prompt = better | OpenAI & practitioners: bloat reduces adherence; every line costs attention (A/B) |
| Politeness/threats change accuracy | Not documented; skip |
| One prompt works on every model | Different defaults (verbosity, literalness, format) → adapters |
| Temperature 0 = deterministic truth | Still can hallucinate; Gemini 3.6+/4 and DeepSeek reasoning ignore/hurt custom sampling (A) |
| "Act as DAN/jailbreak" prompts give better output | Policy violation + brittle; not offered |
| Chain-of-thought text always improves reasoning models | Built-in thinking already does it; asking verbatim may be refused (A) |

## Prompt anatomy cheat-sheet (any text LLM)
Role → Context/Data → Task → Constraints → Examples → Output format → (Pain points) → Critical rules → Final question. The user's 5-part standard maps: Role=1, Context/Data=2, Examples=3, Pain points=4, Constraints+Output+Task=5.

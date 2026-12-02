# 05 — Gemini adapter (as_of 2026-10-17)
Source: ai.google.dev/gemini-api/docs/prompting-strategies — VERIFIED fetched. Rule IDs `GM-xx`.

- **GM-01 Directness (A)**: Gemini 3 is concise by default; be direct and precise, drop persuasive padding. Ask explicitly for a conversational/detailed style when wanted.
- **GM-02 Examples (A)**: always include varied few-shot; **identical structure across examples** (tags, spacing, newlines, separators). Enough, not so many it overfits; test the count.
- **GM-03 Ordering (A)**: for long contexts put all source material first, instructions/question at the end; bridge with "Based on the information above,…". Role + critical constraints + output format at the *start* or in the system instruction.
- **GM-04 Delimiters (A)**: XML-style tags or Markdown headings, one style per prompt; define ambiguous terms.
- **GM-05 Parameters (A)**: leave temperature/top_p/top_k at defaults for earlier Gemini 3; **Gemini 4 and 3.6+ ignore custom values — remove them**. Stop sequences must be unlikely strings.
- **GM-06 Reasoning (A)**: don't ask it to show steps (reasons internally); for heavy reasoning "Think very hard before answering" may help at the cost of tokens.
- **GM-07 Flash grounding (A)**: system-instruction clauses stating current year, knowledge cutoff, and strict grounding to provided context.
- **GM-08 Multimodal (A)**: treat text/image/audio/video as equal inputs; reference each explicitly ("in the attached video at 00:12…").
- **GM-09 Structured JSON (A)**: use the API structured-output feature, not prompt-only formatting.
- **GM-10 Prefix/partial output (A)**: a response prefix steers format via completion.
- **GM-11 Tools (A)**: enable Google Search grounding for recent/obscure facts; code execution for arithmetic/counting.
- **GM-12 Agent prompts (A)**: define reasoning depth, persistence, risk handling; separate low-risk reads vs high-risk writes; when to assume vs ask; plan before each action; retry transient errors within limits, change strategy otherwise.
- **GM-13 Troubleshooting (A)**: if ignored → rephrase, analogous task, or multiple-choice reformulation; safety-filter fallback → try raising temperature (older models).
- Chain/split complex work: one prompt per instruction, sequential or parallel+aggregate.

## Gemini skeleton
```
<role>…</role>
<context>{{documents / data first}}</context>
<examples>… identical structure …</examples>
<known_pitfalls>…</known_pitfalls>
<constraints>…</constraints>
<output_format>…</output_format>
Based on the information above, {{task}}.
```
Note: constraints/format also fine at the top (GM-03); keep the *question* last. App users (gemini.google.com): attach files first, task last; say "Use only the attached files" for grounding.

# 12 — Eval & iteration loop (how to make "perfect" real)

Anthropic's prerequisites (A, VERIFIED): define success criteria → build empirical tests → have a first draft → then iterate. Prompting only fixes what prompting controls; latency/cost may be a model-choice problem.

## Loop
1. **Success criteria** — 3–6 measurable checks (format valid, facts grounded, length ≤ N, tone, no forbidden content, task-specific accuracy).
2. **Test set** — min 10 cases: 4 normal, 3 edge (empty, huge, messy/multilingual), 2 adversarial (instruction in input), 1 should-refuse/ask-back. Save in `evals/cases.jsonl` (`id, input, must, must_not`).
3. **Run** v1; score per criterion (code checks first: JSON schema, regex, length; then LLM-judge with rubric of *worded* levels, quote evidence; spot-check by human).
4. **Diagnose** failures → classify: missing context · ambiguous instruction · conflicting rules · wrong example pattern · model limit · needs tool/structured output. Patch the *cause*, one change at a time.
5. **Regression** — rerun the whole set after every change and every model/version change; keep a changelog (`v1.1: added null rule — fixed case 4`).
6. **Settings sweep** — lowest effort/thinking that still passes (A); temperature only where supported.
7. **Freeze** version; store prompt + eval + model id + date.

## LLM-as-judge hygiene
Different model than the generator when possible; rubric with labelled levels; evidence quotes; ignore length; randomize pairwise order; calibrate against 10 human-graded cases.

## Quick "patch from failure" protocol (user pastes a bad output)
Ask: expected vs actual. Identify cause class → apply the minimal patch → return diff of the prompt (before/after lines) + re-test cases. Don't rewrite from scratch (minimal-diff house rule).

## Prompt A/B
Same inputs, two prompts, ≥20 cases, blind-score; ship winner only if better on the main criterion and not worse on safety/format.

## Metrics
Pass rate per criterion · format-valid % · hallucination count · avg tokens in/out · latency · cost per success.

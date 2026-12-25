# 11 — Anti-patterns, pre-ship checklist, lint rules

## Anti-patterns (ID · pattern · fix · grade)
| ID | Anti-pattern | Fix |
|---|---|---|
| AP-01 | `You are a helpful assistant.` as the whole role | specific role + audience + success (A) |
| AP-02 | Vague quality words: good, nice, short, some, etc., appropriate, professional | measurable spec (A) |
| AP-03 | ALL-CAPS / CRITICAL / MUST / NEVER everywhere | calm rule + reason; reserve for real hard limits (A) |
| AP-04 | Only negatives ("don't use markdown") | state desired style (A) |
| AP-05 | Contradictory rules ("be concise" + "be thorough") | decision tree / priority order (A) |
| AP-06 | Wall of rules, no examples | add 2–3 diverse examples (A) |
| AP-07 | Examples all identical shape/length | diversify, include edge + refusal (A) |
| AP-08 | Task buried in the middle of long data | data first, task last (A) |
| AP-09 | Mixed delimiters / inconsistent tag names | one style (A) |
| AP-10 | Asking for chain-of-thought dump from reasoning models | brief rationale + effort setting (A) |
| AP-11 | Scripted step-by-step for things the model does well | outcome + criteria (A, GPT-5.6/Opus 5) |
| AP-12 | "Double-check your work" on Opus 5 | remove (A) |
| AP-13 | Prompt-only JSON when schema enforcement exists | structured outputs (A) |
| AP-14 | Asking the model to count words/characters | validate in code (A) |
| AP-15 | Numeric rating scales | worded scales (A, Mistral) |
| AP-16 | Untrusted input inline without delimiters | tags + data policy (A) |
| AP-17 | Placeholders left in final prompt (`…`, `[insert]`, TBD) | fill or `{{VAR}}` listed (house rule) |
| AP-18 | One mega-prompt for several jobs | chain (A) |
| AP-19 | Copy-pasting prompts across models | use adapter (A) |
| AP-20 | Stale parameters (Claude prefill / budget_tokens; Gemini 4 temperature) | per `03`/`05` (A) |
| AP-21 | Persona stack + jailbreak roleplay | one role; no jailbreaks (policy) |
| AP-22 | No uncertainty policy → invention | "if absent say unknown/null/ask" (A) |
| AP-23 | No test cases | add 3 (A) |
| AP-24 | "Be brief" only (OpenAI 5.6 overshoots) | explicit caps (REPORTED) |
| AP-25 | Keyword soup for image/video | structured natural-language brief (REPORTED) |
| AP-26 | Negative phrases in Suno Style | Exclude field (REPORTED) |
| AP-27 | Bloated rules file > ~200 lines | trim, split, hooks/skills (REPORTED) |
| AP-28 | Stating today's date / cutoff missing for time-sensitive tasks | add date + tools (A) |

## Pre-ship checklist (silent self-review before delivering)
1. All 5 parts present, in order, labelled for the target model. 2. Role = identity+audience+success. 3. Data before task. 4. Examples diverse, labelled as illustrations. 5. Pain points are symptom→why→do-instead. 6. Critical rules ≤7, calm, testable, with reasons; output format measurable; uncertainty rule; scope rule; task last. 7. No contradictions/vague words/placeholders. 8. Delimiters consistent; untrusted data fenced. 9. Model-specific traps (CL/GP/GM/OM/MD/CA) cleared. 10. Settings line given. 11. Three tests given. 12. Token-lean: delete any line whose removal wouldn't change output. 13. Safe: no secrets/PII, no policy-violating ask. 14. multilingual/locale handled. 15. Power words: only the ones the task needs, each with its limit, supported by the target, listed in the `Power words:` line.

## Lint rules (implemented in `scripts/prompt_lint.py`)
ERROR: missing part(s); part-order violations (data/examples after critical block); unresolved placeholders (bare `...`, `TBD`, `[insert`, `lorem`); Claude target using prefill language or budget_tokens; no output format. WARN: concise+thorough contradiction; mixed XML+Markdown heading style (Claude); user input without data policy; no uncertainty policy; >7 critical rules; ALL-CAPS words ≥3; >2 absolutes (`always`/`never`/`must`) per 100 words; vague words; <2 examples (Full); verification-request on Opus 5 target; "show your reasoning/step by step" on reasoning target; Gemini 4 sampling params; very long (>1500 words for Lean). Power words (`14`): WARN PW_NO_LIMIT (word without its behavior or limit), PW_UNSUPPORTED (target lacks sub-agents, worktrees or model switching), PW_RSI_EXPAND, PW_DEPRECATED (Claude Code advisor), PW_MEDIA (agent words in a media prompt); INFO PW_MANY (more than 7). INFO: variables list.

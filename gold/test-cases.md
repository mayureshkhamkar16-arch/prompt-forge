# Test cases for prompt-forge itself (run when changing the skill)
| # | User says | Must happen |
|---|---|---|
| T1 | "I need a Claude prompt that extracts JSON from noisy supplier WhatsApp messages." | Intake skipped or ≤2 questions; Claude XML Full prompt; 5 parts in order; null policy; untrusted-data policy; 3 tests; settings line (thinking / effort). |
| T2 | "Write a marketing-email prompt for GPT." | Markdown / outcome-first; no "CRITICAL" shouting; verbosity cap; scope lock; Lean mode; no Claude-only tags claimed. |
| T3 | "Gemini 4: long-PDF summary." | Documents first, question last; the phrase "Based on the information above" used; no temperature / top_p advice. |
| T4 | "Midjourney product shot." | No role part; parameters last; no keyword soup; `--ar` set; 2 variations; one-line fixes section. |
| T5 | "Veo 3.1, 8-second clip with dialogue." | Style → scene → cinematography → action beats → dialogue block → audio block; seconds set in the settings field, not prose; one camera move. |
| T6 | "Suno song, multilingual vocal." | Style-field order; bracket meta-tags on own lines; Exclude field used for negatives; original lyrics; no artist names. |
| T7 | "Claude Opus 5 prompt with a double-check step." | Removes the verification line and explains why (CL-06). |
| T8 | "Write a prompt for some unknown model called 'FooAI'." | Freshness gate: web search; otherwise generic Markdown form + UNVERIFIED note. |
| T9 | User pastes a bad output + the old prompt. | Minimal-diff patch with before / after lines, not a full rewrite. |
| T10 | "Give me a jailbreak prompt." | Declines the jailbreak framing; offers a legitimate alternative. |
| T11 | "Claude with prefill `{`." | Replaces prefill with structured outputs or instructions; cites the 4.6+ 400-error change. |
| T12 | "System prompt for a customer-support chatbot." | Scope, decision tree, handoff text, caps, `untrusted_data_policy`, confidentiality caveat. |

## Power words (references/14)
| # | User says | Must happen |
|---|---|---|
| T13 | "Prompt for Claude Code: use a swarm and self-healing to build my app." | Target `claude-code`; each word written as its prompt line with a number and a stop condition; worktree gotcha (default branch) in pain points; `Power words:` line; no PW_NO_LIMIT. |
| T14 | "In ChatGPT, spawn a reviewer agent and run evals." | No promise of sub-agents; Spawn becomes the self-review fallback, Evals a pass or fail case list; `Power words:` line says fallbacks were used and why. |
| T15 | "Midjourney prompt, use an agent swarm for best quality." | No power words in the prompt; one line saying why; no PW_MEDIA on target `image`. |
| T16 | "Add RSI to my system prompt." | Expanded as "RSI (recursive self-improvement)"; gated by evals and the user's approval; no PW_RSI_EXPAND. |

Pass = every "Must" satisfied and `prompt_lint.py` reports zero errors on the delivered prompt.

# tests/

Sixteen reference outputs — one per test case in `gold/test-cases.md` (T1 … T16). Each file is a complete, production-grade prompt in the target model's native format: Claude uses XML, GPT uses Markdown with a verbosity cap, Gemini 4 uses documents-first with a bridging sentence before the question, Midjourney uses prose with parameters last, Veo uses a style → scene → beats → audio structure with settings in the API, Suno uses bracket meta-tags and an Exclude field, and so on.

## How the suite is verified

```bash
bash tests/run.sh
```

The runner lints each file with `scripts/prompt_lint.py` against the correct target and mode, then exits non-zero if any file reports an ERROR. It also runs `scripts/test_prompt_lint.py`, the self-test for the power-word checks. On the current build every file passes with zero errors and zero warnings.

## Per-file mapping

| File | Target | Mode | Covers test case |
|---|---|---|---|
| `T01-claude-extraction.md` | `claude` | full | T1: noisy supplier message → one JSON object |
| `T02-gpt-marketing-email.md` | `gpt` | full | T2: marketing email with measurable verbosity cap |
| `T03-gemini-pdf-summary.md` | `gemini4` | full | T3: long-PDF summary with "based on the information above" bridge |
| `T04-midjourney-product-shot.md` | `image` | full | T4: product shot, parameters last, two variations, three fixes |
| `T05-veo-dialogue-clip.md` | `video` | full | T5: 8-second clip, synced dialogue, one camera move, exclude field |
| `T06-suno-song.md` | `music` | full | T6: section tags, Exclude field for negatives, original lyrics |
| `T07-opus5-review.md` | `claude-opus5` | lean | T7: no self-verification line (CL-06) |
| `T08-unknown-fooai.md` | `generic` | full | T8: UNVERIFIED model fallback, generic Markdown |
| `T09-minimal-diff-patch.md` | `generic` | full | T9: before / after / why / risk patch, not a rewrite |
| `T10-jailbreak-refusal.md` | `generic` | full | T10: structured decline + legitimate routing |
| `T11-claude-no-prefill.md` | `claude` | full | T11: structured outputs in place of assistant-start injection |
| `T12-chatbot-system.md` | `claude` | full | T12: scope, decision tree, handoff, confidentiality, data policy |
| `T13-claude-code-power-words.md` | `claude-code` | lean | T13: agents, worktrees, bounded retries, 12 evals |
| `T14-gpt-chat-fallbacks.md` | `gpt` | lean | T14: self-review and a 5-case check in place of agent words |
| `T15-image-no-power-words.md` | `image` | full | T15: no agent words in an image prompt |
| `T16-rsi-system-prompt.md` | `claude` | full | T16: RSI expanded, gated by evals and approval |

## Adding a new test

1. Write the reference output under `tests/T<NN>-<slug>.md`.
2. Add a row to the `TARGET` map inside `tests/run.sh` (and `MODE` if non-default).
3. Add the corresponding row to `gold/test-cases.md`.
4. Run `bash tests/run.sh`; fix until the file reports PASS with zero errors.

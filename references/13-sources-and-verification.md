# 13 — Sources, verification record, freshness gate

## Verified this build (2026-12-02) — fetched
| Claim area | Source | Status |
|---|---|---|
| Sora 2 product retired 2026-04-26; API withdrawn | OpenAI Sora blog + multiple third-party retire notices | VERIFIED (deprecation); the exact API cut-off date varies by source — do not quote one |
| 2026-Q4 video landscape: Veo 3.1 (premium), Runway Gen-4.5 (controllability), Kling 3.0 (value), Luma Ray 2, Pika 2.2, Minimax Hailuo 02 | Artificial Analysis leaderboard + DEV/Digit/Picsart comparisons | REPORTED (rankings shift; verify live) |
| Higgsfield structure: Soul 2.0 (image, per-model Soul IDs) · DoP = "Higgsfield Standard" (I2V, preset carries camera logic) · Cinema Studio · WAN camera control; brief-over-keywords prompt guidance | higgsfield.ai help centre + academy posts | VERIFIED (structure); pricing figures across pages conflict — check live page |
| Claude Opus 4.7 literal instruction-following; retune "be suggestive" wording to explicit "make the change" | third-party summaries of Anthropic's Opus 4.7 guide (31-page PDF) | REPORTED — confirm on platform.claude.com model page |

## Verified in the previous build (2026-10-17)
| Claim area | Source | Status |
|---|---|---|
| Anthropic general principles, XML, examples 3–5, role, long-context (+30%), output control, prefill removed 4.6+, adaptive thinking/effort, budget_tokens 400 on 4.7+, tool-use/agentic/subagent snippets, anti-overengineering | platform.claude.com …/claude-prompting-best-practices | VERIFIED |
| Opus 5 specifics: effort default high, verbosity longer, remove verification/re-check lines, scope & delegation snippets, no verbatim-reasoning prompts, thinking-disabled artifacts, 1M context | platform.claude.com …/prompting-claude-opus-5 | VERIFIED |
| Anthropic prerequisites: success criteria + evals; techniques list | …/prompt-engineering/overview | VERIFIED |
| OpenAI GPT-5.2: structured blocks, verbosity, scope, long-context, ambiguity, tools, reasoning_effort, extraction, migration | developers.openai.com/cookbook/…/gpt-5-2_prompting_guide (page marked archived) | VERIFIED (but archived) |
| OpenAI GPT-5.6 changes (outcome-first, lean prompts, stop-doing list, verbosity param, programmatic tool calling, +10–15% evals) | Decrypt article about OpenAI guide | REPORTED — confirm on OpenAI docs |
| Gemini strategies, Gemini 3 specifics, Gemini 4/3.6+ ignore sampling params | ai.google.dev/gemini-api/docs/prompting-strategies | VERIFIED |
| Mistral prompting capabilities | docs.mistral.ai/guides/prompting_capabilities | VERIFIED |
| Sora 2 anatomy & API constraints | developers.openai.com/cookbook/examples/sora/sora2_prompting_guide | VERIFIED |
| ElevenLabs v3 tags/stability/punctuation | elevenlabs.io/docs/best-practices/prompting | VERIFIED (v3 alpha at time of page) |
| Midjourney V8.x params | blakecrosley.com/guides/midjourney (updated 2026-09-22) | REPORTED (third-party) |
| Suno V5.5 prompting | blakecrosley.com/guides/suno-ai-music-generation | REPORTED (third-party) |
| Video-model comparison | sureprompts.com video guide | REPORTED (third-party) |
| DeepSeek V4 Pro params | Together-hosted page (secondary) | REPORTED |
| CLAUDE.md/rules best practices | techsy.io | REPORTED (author experience) |
| Prompt-injection layered defence | MLflow article (excerpt) | REPORTED |

## Agent capabilities (2026-12-24, for `14`)
| Claim area | Source | Status |
|---|---|---|
| Claude Code subagent frontmatter (`model`, `isolation: worktree` from default branch, `maxTurns`, `autoCompactWindow`), spawn depth and concurrency env vars | code.claude.com/docs/en/sub-agents | VERIFIED (fetched) |
| Claude Code `/advisor` deprecated, off 2027-01-05 (AWS Marketplace Enterprise 2027-01-20), vendor advice: one strong model via `/model` | code.claude.com/docs/en/advisor | VERIFIED (fetched) |
| Claude Code `/compact`, auto-compact window, worktrees | code.claude.com/docs/en/context-window, /worktrees | REPORTED (search summary of official page) |
| Claude API server-side compaction `compact_20260112` beta; advisor tool `advisor_20260301` beta | platform.claude.com compaction and advisor-tool pages | REPORTED |
| Codex subagents, custom TOML agents, concurrency cap, `/compact`, auto compaction, Codex-managed worktrees | developers.openai.com/codex/subagents, /config-reference, /glossary | REPORTED |
| Gemini CLI subagents (`model`, `max_turns`, `timeout_mins`), `/compress`, model routing | github.com/google-gemini/gemini-cli docs | REPORTED |
| Copilot CLI custom agents as subagents, depth caps, `/compact`, `modelPolicy` | docs.github.com Copilot CLI pages | REPORTED |
| Cursor subagents, worktree per parallel agent, `/multitask` | cursor.com/docs/context/subagents, changelog 2026-04-24 | REPORTED |

## NOT verified (treat as hypotheses)
Llama-specific current prompt guidance · Grok/xAI official prompting docs · Perplexity API prompt guidance · Qwen · Runway/Kling/Veo official docs · Cursor official rules docs · Copilot instructions docs · exact GPT-5.6 numbers · Midjourney official V8 docs · Suno official docs · Flux/SD.

## Primary sources to re-check
platform.claude.com/docs (prompting best practices, model pages, migration guide) · developers.openai.com (cookbook + API docs) · ai.google.dev/gemini-api/docs · docs.mistral.ai · docs.midjourney.com · elevenlabs.io/docs · help.suno.com · docs.cursor.com · docs.anthropic claude-code · owasp.org (LLM Top 10).

## Freshness gate (run before delivering a prompt for a model released/updated in the last 90 days, or when the user names a model not in `03–07`)
1. Note today's date. 2. WebSearch (`extended`) "<model> prompting guide official <month year>". 3. WebFetch the vendor doc; compare with the adapter rules; note changed defaults (verbosity, thinking, params, deprecated features). 4. Adjust the prompt; mark rule UNVERIFIED if only blogs support it. 5. Tell the user in one line what you checked.

## Changelog
2026-12-24 — Agent power words: `references/14`, `templates/15`, PW_* lint checks with `scripts/test_prompt_lint.py`, `--target orchestration` scaffold, gold G11 to G13, tests T13 to T16, workflow step 5 and the `Power words:` output line.
2026-12-02 — Media adapter (`07-media-ai.md`) refreshed with the current public-model landscape; Sora 2 moved to a legacy section following OpenAI's product retirement; companion-skill workflow (`ponytail`, `caveman`) documented in `SKILL.md`; sources log updated.
2026-10-17 — Initial release.

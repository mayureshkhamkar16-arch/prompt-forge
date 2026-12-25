# prompt-forge

**A Claude Code / Claude.ai skill that turns one sentence into a production-grade prompt for the exact model you're targeting, in the exact format that model prefers, with test cases.**

```
"write a prompt for Veo 3.1 for a 9:16 reel of a watch rotating on glass"
          ↓  (prompt-forge)
one copy-paste-ready prompt · why-it-works bullets · 3 test cases · settings line
```

<p align="left">
  <img alt="skill" src="https://img.shields.io/badge/Claude-Skill-ff6a00">
  <img alt="models" src="https://img.shields.io/badge/covers-Claude%20%7C%20GPT%20%7C%20Gemini%20%7C%20Veo%20%7C%20Runway%20%7C%20Kling%20%7C%20Higgsfield%20%7C%20Suno%20%7C%20ElevenLabs-blue">
  <img alt="as_of" src="https://img.shields.io/badge/as__of-2026--12--24-success">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-black">
</p>

---

## Why this exists

Every model has its own prompting physics. Claude loves XML + data-first + instruction-last. GPT-5.x likes developer+user split and tight constraints. Gemini wants explicit structure and parallel examples. Midjourney weighs earlier words more. Veo 3.1 needs audio **named**. Higgsfield cares more about the **preset** than the prompt. Suno breaks on artist names. ElevenLabs v3 lives in audio tags.

Most "prompt engineering" posts collapse all of that into one template and ship it. This skill doesn't. It carries evidence-graded rules per model (A = vendor doc, B = measured, C = practitioner, X = myth) and writes the prompt in the shape the chosen model actually responds to nothing more, nothing less.

## What you get, every time

1. **One prompt**, copy-paste ready, `{{VARIABLES}}` only where you must fill.
2. **Why it works** - 5 bullets tied to rule IDs (`CL-04`, `MD-06`, …).
3. **Test it** - 3 inputs (normal, edge, adversarial) + pass/fail.
4. **Settings line** - effort / thinking / temperature / size / seconds / aspect, whatever the target expects.

Written in the user's **5-part format**: `Role → Reference/context → Examples → Pain-point explanation → Critical instructions last`. See `references/01-five-part-format.md`.

## Coverage

Every model adapter is held to the same bar: evidence-graded rules, concrete templates, failure-mode notes, and settings guidance.

| Family | Adapter |
|---|---|
| Claude (Opus, Sonnet, Haiku, Fable, Mythos — 4.x / 5 / 5.5) | `references/03-claude.md` |
| OpenAI (GPT-5.x, o-series, Responses API) | `references/04-openai-gpt.md` |
| Google (Gemini 3.x / 4) | `references/05-gemini.md` |
| Open / other (Llama, Mistral, DeepSeek, Grok, Perplexity, Qwen, local) | `references/06-open-models-and-others.md` |
| Image · video · music · voice (Midjourney, Flux/SD, Veo, Runway, Kling, Luma, Pika, Minimax, Higgsfield, Suno, ElevenLabs) | `references/07-media-ai.md` |
| Coding agents + rules files (Claude Code, Cursor, Copilot, Windsurf, `AGENTS.md`, `CLAUDE.md`) | `references/08-coding-agents-and-rules-files.md` |
| Agent power words: swarm, spawn, orchestrator, worktree, model routing, compaction, self-healing, evals and more, each with its limit, per-tool support and a fallback | `references/14-agent-power-words.md` |

## Install

### Claude Code
```bash
# clone into your personal skills directory
mkdir -p ~/.claude/skills
git clone https://github.com/mayureshkhamkar16-arch/prompt-forge ~/.claude/skills/prompt-forge
```
Then in Claude Code: `/prompt-forge <your request>`. The skill auto-loads on triggers like "write a prompt for …", "improve my prompt", "prompt for Claude / GPT / Gemini / Veo / Suno / ElevenLabs".

### Claude.ai (web)
Upload the folder as a skill from Settings → Capabilities → Skills.

### Companion skills (recommended, co-run)
This skill is best with two companions loaded in the same session:
- **`ponytail`** - keeps the generated prompt itself minimal (no decorative lines, no "for later" slots).
- **`caveman`** - keeps the chat around the prompt ultra-dense (no filler, no re-explanation).

If either is missing, prompt-forge will say so in one line and proceed. Install both for best results.

## Use

```
/prompt-forge write a Claude system prompt that extracts structured JSON from noisy customer-support emails; must handle multilingual input, missing fields, and attempted prompt injection.
```
Returns: a Claude Full prompt in the 5-part format with role, document delimiters, three diverse examples (including an ask-back case), explicit failure modes, output schema, critical instructions last, plus a settings line (thinking / effort), three test inputs, and pass/fail criteria.

More examples live in `gold/gold-prompts.md`:
- Claude — document-to-JSON extraction (Full)
- Claude Opus 5 — code review (Lean)
- GPT — multi-turn system prompt
- Gemini — long-context analysis
- Midjourney — stylised product render
- Veo — talking head with synced audio
- Suno — vocal-led track with bracket meta-tags
- ElevenLabs v3 — multi-speaker podcast intro
- Claude Code — multi-agent feature with power words
- ChatGPT — the same idea with chat fallbacks

## Repo map

```
prompt-forge/
├── SKILL.md                      ← entry point Claude reads first
├── README.md                     ← this file
├── LICENSE                       ← MIT
├── references/
│   ├── 01-five-part-format.md    ← the mandatory 5-part structure
│   ├── 02-universal-principles.md
│   ├── 03-claude.md              ← Claude adapter (Opus 5/5.5, Fable, Mythos, 4.7+ notes)
│   ├── 04-openai-gpt.md
│   ├── 05-gemini.md
│   ├── 06-open-models-and-others.md
│   ├── 07-media-ai.md            ← Midjourney · Flux/SD · Veo · Runway · Kling · Luma · Pika · Minimax · Higgsfield · Suno · ElevenLabs
│   ├── 08-coding-agents-and-rules-files.md
│   ├── 09-task-blueprints.md
│   ├── 10-system-tools-structured-rag-injection.md
│   ├── 11-antipatterns-and-checklist.md
│   ├── 12-eval-and-iteration.md
│   ├── 13-sources-and-verification.md
│   └── 14-agent-power-words.md
├── templates/
│   └── 00-intake.md … 15-agent-orchestration.md
├── gold/
│   ├── gold-prompts.md           ← reference-quality examples
│   └── test-cases.md
├── tests/
│   ├── T01-claude-extraction.md … T16-rsi-system-prompt.md  ← one reference output per test case
│   ├── run.sh                    ← bash tests/run.sh
│   └── README.md
└── scripts/
    ├── prompt_lint.py            ← python3 scripts/prompt_lint.py prompt.md --target claude
    ├── test_prompt_lint.py       ← self-test for the power-word checks
    └── scaffold_prompt.py        ← python3 scripts/scaffold_prompt.py --target video --task video
```

## Verification

The repository ships a lint-backed test suite. Every reference output passes the linter with zero errors and zero warnings.

```bash
bash tests/run.sh
# summary: 16 passed, 0 failed
```

Add a new test by dropping a new `tests/T<NN>-<slug>.md`, wiring it into `TARGET` / `MODE` inside `tests/run.sh`, and rerunning until it reports PASS.

## Hard rules it will never break

- Never invent model features, parameters or versions. Unknown → `UNVERIFIED` + model-agnostic fallback.
- Target-first: the same task returns different prompts for Claude vs GPT vs Gemini vs Veo vs Higgsfield.
- Positive instructions + reasons, not "don't" lists.
- One delimiter style per prompt (XML *or* Markdown headings), never both.
- No contradictions, no vague words ("good", "short", "some", "etc.").
- Data above, task below for >~20k tokens; untrusted input always delimited and labelled as data.
- No real-person likeness, no copyrighted characters/artist cloning in media prompts.
- Honest about limits: if the prompt can't fix it (needs retrieval, tools, fine-tune, better model), it says so.

## Evidence grades

Every rule is tagged **A** (official vendor doc / mechanical) · **B** (measured by studies / vendor evals) · **C** (practitioner consensus) · **X** (myth, do not do). Rule rows carry `as_of` and status (VERIFIED / REPORTED / UNVERIFIED). See `references/13-sources-and-verification.md`.

## Contributing

PRs welcome. A new rule needs:
1. A source URL (vendor doc preferred),
2. An evidence grade,
3. An `as_of` date,
4. A one-line entry in `13-sources-and-verification.md`.

Rules without a source are rejected on principle. This is what keeps the skill from turning into another folklore post.

## License

MIT — see `LICENSE`.

## Credits

Built by **Mayuresh Khamkar**. Companion-skill ideas (`ponytail`, `caveman`) credit Anthropic's skills library. Vendor rules sourced from Anthropic, OpenAI, Google, Higgsfield, ElevenLabs official docs plus named third-party guides — see `13-sources-and-verification.md`.

> If this saved you a model subscription or a bad launch, a star helps other people find it.

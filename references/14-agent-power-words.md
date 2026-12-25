# 14 - Agent power words (as_of 2026-12-24)

A power word is shorthand an agent engineer understands at once: "swarm", "worktree", "evals". It helps a prompt only when the same prompt also states three things:
- the **behavior** (what the AI does);
- the **limit** (how many, how far, when to stop);
- the **proof** (what check shows it worked).

It also helps only when the target AI can actually do it. Otherwise write the fallback line. Rule IDs `PW-xx`; lint codes `PW_*` in `scripts/prompt_lint.py`.

## Rules
- PW-01 Pick only what the task needs, usually 2 to 5 words. Image, video, music, voice and simple writing prompts use none. (C)
- PW-02 Never use a word alone. Write its prompt line with the number, the stop condition and the check. A bare word gets ignored or guessed. (C)
- PW-03 Check the target first (support table below). If it cannot do it, use the fallback line, never the word. Promising agents, worktrees or model switches the target lacks makes it pretend. (A: CA-01, policy rule 10)
- PW-04 Expand jargon on first use: "RSI (recursive self-improvement)". Unexpanded, "RSI" reads as a trading indicator or an injury. (C)
- PW-05 Every delivered prompt carries one line: `Power words: <list> - <why>`, or `Power words: none - <why>`. (house rule)
- PW-06 Fill every `{{VAR}}` in a prompt line from the task. A tier name or file path the user cannot map is a placeholder in disguise. (house rule)

## The 13 words

Each word below gives: meaning, prompt line, when to use, when to avoid, which tools can do it (see the support table), fallback and grade.

### 1. Swarm (parallel agents)
- **Meaning:** several agents work at once on independent parts of one job.
- **Prompt line:** "Run up to {{N}} agents in parallel on independent parts. No two edit the same file."
- **Use when:** the work splits into parts with no shared files, such as one agent per module, per page or per audit area.
- **Avoid when:** the parts depend on each other, the job is small (under about 3 files), or the task is sequential debugging.
- **Support:** sub-agent column.
- **Fallback (no sub-agents):** "Handle the parts one at a time in this order: {{ORDER}}. Finish and check each part before starting the next."
- **Grade:** A (CA-06; Codex docs warn that parallel edits create conflicts).

### 2. Compaction
- **Meaning:** before the context window fills, save the working state to a file and continue from it.
- **Prompt line:** "Before context fills, save goal, decisions, open items and errors to {{FILE}}, then continue from it."
- **Use when:** the session is long, multi-step or multi-window.
- **Avoid when:** the task is one-shot or a short chat.
- **Support:** compaction column; most tools also compact by themselves.
- **Fallback (chat without files):** "Every {{N}} turns, write a 5-line state summary (goal, decisions, open items, errors, next step). I will paste it into a new chat if needed."
- **Grade:** A (CA-04: state on disk, fresh window over compaction).

### 3. Model routing
- **Meaning:** the right size of model for each piece of work.
- **Prompt line:** "Use {{SMALL}} for search and simple edits, {{MID}} for normal work, {{TOP}} for planning and hard bugs."
- **Use when:** the tool can pick a model per sub-agent or per call, and the work mixes trivial and hard parts.
- **Avoid when:** one model is fixed (chat apps, a single API call), or the task is short.
- **Support:** model column.
- **Fallback:** drop the line and set the one model in settings. In API pipelines, route in code, not in the prompt.
- **Grade:** B (vendor cost guides; Claude Code subagent `model` field VERIFIED).

### 4. RSI (recursive self-improvement)
- **Meaning:** the instructions improve themselves run after run, gated by evals and a human.
- **Prompt line:** "After each run, propose one improvement to these instructions. Apply it only if the evals improve and I approve."
- **Use when:** the prompt, agent or rules file runs often and has an eval set.
- **Avoid when:** it is a one-off prompt, or there are no evals (unmeasured self-edits drift).
- **Support:** any AI can propose; applying needs files and a human gate.
- **Fallback:** "At the end, list one change to this prompt that would have prevented today's biggest mistake."
- **Grade:** C (practitioner pattern); the eval gate is A (`12`).

### 5. Sub-agent roles
- **Meaning:** named jobs with a fixed return shape.
- **Prompt line:** "Roles: researcher, builder, tester, reviewer. Each returns {{FORMAT}}."
- **Use when:** there are 2 or more agents and their outputs get merged.
- **Avoid when:** a single agent does a single task. A persona stack in one prompt is AP-21.
- **Support:** sub-agent column.
- **Fallback (one model):** "Work in phases: research, build, test, review. Start each phase with a heading and end it with {{FORMAT}}."
- **Grade:** C.

### 6. Spawn
- **Meaning:** start a sub-agent, only when it pays off.
- **Prompt line:** "Spawn a sub-agent only when the work is independent and large. Give it goal, context, limit and stop condition."
- **Use when:** the tool has sub-agents and the model over-delegates or under-delegates (Opus-class models delegate eagerly, CL-08).
- **Avoid when:** the target has no sub-agents.
- **Support:** sub-agent column.
- **Fallback:** "Do the work yourself, in focused steps."
- **Grade:** A (CA-06).

### 7. Token efficiency
- **Meaning:** spend context on what changes the result.
- **Prompt line:** "Read only the files you need. Return changes, not whole files. Never skip checks to save tokens."
- **Use when:** coding agents and long tasks.
- **Avoid when:** the deliverable must be complete text (a contract, a full document); then say "return the full document".
- **Support:** all text AIs.
- **Fallback:** the line works everywhere; in chat use "Show only the changed lines with 3 lines of context."
- **Grade:** A (Anthropic: context is finite; read before edit); the checks clause is the house rule.

### 8. Self-healing
- **Meaning:** on a failed check, fix the root cause and re-run, within a limit.
- **Prompt line:** "If a check fails, find the root cause, fix it and re-run. Max 3 attempts, then report what blocks you."
- **Use when:** the agent can run checks (tests, lint, build).
- **Avoid when:** it cannot run anything (chat).
- **Support:** any tool that can run commands.
- **Fallback (no execution):** "Before answering, list how this could fail and correct it. Tell me which command to run to confirm."
- **Grade:** A (CA-01 verification loop; bounded retries, B08).

### 9. Advisor
- **Meaning:** a working model consults a stronger model only at hard decisions and keeps doing the work itself.
- **Prompt line:** "Work on {{MID}}. Consult {{TOP}} as an advisor only before choosing an approach, when the same error repeats, and before calling the task done, at most {{N}} times."
- **Use when:** cost matters and the tool has an advisor or per-call model choice.
- **Avoid when:** the tool has no such feature. Note that Claude Code's `/advisor` is deprecated (shown below).
- **Support:** advisor column.
- **Fallback:** "At those three moments, stop and review your plan as a strict senior reviewer before you continue."
- **Grade:** A where the feature exists (status in the table).

### 10. Factory (staged pipeline)
- **Meaning:** a fixed line of stages, each with a gate.
- **Prompt line:** "Move through spec, plan, build, test, review, ship. Do not advance until the stage check passes."
- **Use when:** whole features or products, and repeatable work.
- **Avoid when:** one-line fixes and questions.
- **Support:** all text AIs; gates need execution to be real.
- **Fallback (chat):** "Show each stage's output and wait for my 'next' before the following stage."
- **Grade:** C (pattern); gates A (CA-01).

### 11. Orchestrator
- **Meaning:** one agent splits, assigns, merges and answers once.
- **Prompt line:** "You are the orchestrator: split the work, assign it, merge results, give me one final answer."
- **Use when:** there are 2 or more sub-agents or roles.
- **Avoid when:** it is a single-step task.
- **Support:** sub-agent column (with no sub-agents, the orchestrator assigns phases to itself).
- **Fallback:** "Split the work into numbered parts, do them in order, then give one merged answer."
- **Grade:** A (Anthropic orchestrator-workers pattern).

### 12. Work tree (git worktree)
- **Meaning:** each code-writing agent edits its own checkout and branch, so parallel edits never collide.
- **Prompt line:** "Give each code-writing agent its own git worktree and branch. Merge one at a time after tests pass."
- **Use when:** 2 or more agents write code in parallel.
- **Avoid when:** a single agent, read-only agents, or the repo is not git.
- **Gotcha (Claude Code, VERIFIED):** an `isolation: worktree` subagent branches from the default branch, not the session's HEAD, so it does not see uncommitted work. Commit first or set `worktree.baseRef`.
- **Support:** worktree column.
- **Fallback:** "One agent writes at a time; others only read and report."
- **Grade:** A (Claude Code docs).

### 13. Evals
- **Meaning:** fixed test cases with pass criteria that score the result.
- **Prompt line:** "Score the result against these {{N}} test cases and report the pass rate."
- **Use when:** any recurring prompt, agent or feature, and as the gate for RSI.
- **Avoid when:** never, really; for a one-off, 3 cases are enough (`12`).
- **Support:** all text AIs; running them automatically needs execution.
- **Fallback:** "Check your answer against these {{N}} cases and mark each pass or fail."
- **Grade:** A (Anthropic and OpenAI eval guidance, `12`).

## Support table (checked 2026-12-24)

Status:
- **VERIFIED**: the official page was fetched in this build.
- **REPORTED**: from search summaries of official pages; re-fetch before quoting exact limits.
- **UNVERIFIED**: not checked.

| Target | Sub-agents | Model per agent | Worktrees | Compaction | Advisor | Status |
|---|---|---|---|---|---|---|
| Claude Code | yes, custom in `.claude/agents/`; `maxTurns`; nesting via `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`; cap via `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | `model:` sonnet, opus, haiku, fable, full id, inherit; `CLAUDE_CODE_SUBAGENT_MODEL` | `isolation: worktree` (branches from the default branch) | `/compact [focus]`, auto-compact, per-subagent `autoCompactWindow` (100000 or more) | `/advisor` **deprecated**: off 2027-01-05 (Enterprise via AWS Marketplace 2027-01-20); vendor advice is one strong model via `/model` | VERIFIED |
| Claude API | your code orchestrates (no built-in sub-agents in Messages) | per request | n/a | server-side compaction `compact_20260112` (beta) | advisor tool `advisor_20260301` (beta) | REPORTED |
| Codex (CLI, app) | yes, `/subagents`, custom TOML in `~/.codex/agents/`, `agents.max_concurrent_threads_per_session` | default subagent model in `[agents]` config | Codex-managed worktrees (app) | `/compact`, auto compaction | none found | REPORTED |
| Gemini CLI | yes, custom subagents with `model`, `max_turns`, `timeout_mins` (older versions: `experimental.enableAgents`) | `model` per subagent; auto model routing with fallback | none found | `/compress` | none found | REPORTED |
| GitHub Copilot CLI | yes, custom agents run as subagents; depth and concurrency capped | `modelPolicy` | none found | `/compact [focus]`, auto-compact | none found | REPORTED |
| Cursor | yes, `.cursor/agents/`, `/multitask` | per agent | yes, a worktree per parallel agent | none found | none found | REPORTED |
| Chat apps (Claude, ChatGPT, Gemini) | no user-defined sub-agents in a normal chat | no | no | automatic, not prompt-controlled | no | UNVERIFIED: use fallbacks |
| Image, video, music, voice tools | n/a | n/a | n/a | n/a | n/a | use no power words |

Sources:
- code.claude.com/docs/en/sub-agents and /advisor (fetched 2026-12-24);
- code.claude.com/docs/en/worktrees and /context-window;
- platform.claude.com compaction and advisor-tool pages;
- developers.openai.com/codex/subagents, /config-reference and /glossary;
- github.com/google-gemini/gemini-cli docs/core/subagents.md and docs/cli/model-routing.md;
- docs.github.com Copilot CLI custom agents and command reference;
- cursor.com/docs/context/subagents and the 2026-04-24 changelog.

## Combos that work
- Coding agent, one feature: Token efficiency + Self-healing + Evals.
- Big refactor in a sub-agent tool: Orchestrator + Sub-agent roles + Swarm + Work tree + Evals.
- Long autonomous run: Factory + Compaction + Self-healing.
- Cost-sensitive pipeline: Model routing (or Advisor where live) + Token efficiency.
- Recurring prompt: Evals + RSI.
Template: `templates/15-agent-orchestration.md`. Before and after examples: `gold/gold-prompts.md` G11 to G13.

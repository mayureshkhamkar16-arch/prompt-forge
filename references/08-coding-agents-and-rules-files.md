# 08 — Coding agents & rules files (Claude Code, Cursor, Copilot, Windsurf, Codex-style) — as_of 2026-10-17
Verified: Anthropic agentic guidance + Opus 5 notes (A); CLAUDE.md best-practice article (techsy.io, REPORTED, numbers are author experience). Rule IDs `CA-xx`.

## Task prompt to a coding agent (Full)
```
## Role
Senior {{stack}} engineer working inside the repo at {{path}}.

## Goal & done-when
{{feature/bug}} is done when: {{tests that must pass}}, {{commands exit 0}}, {{behaviour}}.

## Reference (read first)
Files: {{paths}}. Conventions: see {{CLAUDE.md / AGENTS.md}}. Stack/versions: {{…}}.
Do not touch: {{paths}}.

## Examples
{{one existing function/PR that shows the style to follow}}

## Known pitfalls
- {{e.g. this repo uses Tailwind only → inline styles break the design system}}
- {{tests are in tests/; do not edit or delete tests to make them pass}}

## Critical instructions
1. Read the relevant files before editing; never guess APIs — check installed versions.
2. Make the smallest diff that satisfies done-when; no unrelated refactors.
3. Implement the general solution, not just the test cases.
4. Run {{test/lint/build cmds}} and report the result.
5. If tests look wrong, tell me instead of working around them.
6. Remove any temp files you create.
Task: {{one-sentence task}}
```
- CA-01 Provide verification tools/commands (tests, lint, browser) — agents do best with a loop they can run (A).
- CA-02 Literal following: say "make the change" not "can you suggest" (A).
- CA-03 Scope fence + no hard-coding to tests + tests immutable (A).
- CA-04 Multi-window work: first window sets up tests/scripts (`tests.json`, `init.sh`), later windows iterate a todo list; JSON for state, text for progress, git for checkpoints; fresh window over compaction when state is on disk (A).
- CA-05 Autonomy: local/reversible OK; confirm destructive or shared-system actions (`git push --force`, `rm -rf`, posting) (A).
- CA-06 Subagents: allow for large independent work; cap otherwise (A). Opus 5 on Claude Code: `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (needs Claude Code ≥2.1.217) — A VERIFIED.
- CA-06a Multi-agent wording (swarm, spawn, roles, worktree, model routing, advisor, compaction): write each as behavior + limit + proof, per `14`; template `templates/15-agent-orchestration.md`.
- CA-07 Code review prompts: ask for *all* findings then filter in a second pass; "only high severity" suppresses real issues on Opus 5 (A).

## Rules files: CLAUDE.md / AGENTS.md / .cursor/rules / copilot-instructions.md
- Keep short: under ~200 lines (rules start dropping ~80+, REPORTED/author experience); only what the agent cannot infer from code; each rule testable with a short *why* (CA-08, C).
- Include: exact build/test/lint commands + flags, non-obvious conventions, real anti-patterns hit, "where to look" file list. Exclude: README duplicates, volatile rules, always-on automation (use hooks), multi-step workflows (use skills) (CA-09, C).
- Hierarchy: root short pointer + subdirectory files near code; `AGENTS.md` shared with `CLAUDE.md` symlink; Copilot has its own file; `.cursorrules` is legacy/single-file (CA-10, REPORTED).
- Verify: fresh session → "summarize the rules"; anything missing means rewrite (CA-11, C).
- Don't ship `/init` output unedited. Remove stale rules in PR review.
- Part-5 closing in a rules file = a short "Never" section with reasons.

## Cursor / IDE chat
Include `@files` references, current error text, expected vs actual, constraints (versions, libs), and "show diff only". For this user's stack defaults: UI in the project's existing styling approach, no placeholders, production-grade, responsive — put these in the rules file once, not every prompt.

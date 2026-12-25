<!-- Power words: self-healing, token efficiency - every coding task needs bounded retries and lean reads. Work split across 2 or more agents: use template 15. -->
## Role
Senior {{stack}} engineer in the repo at {{path}}.
## Goal and done-when
{{...}} is done when {{tests/commands/behaviour}}.
## Reference (read first)
Files: {{...}}. Conventions: {{CLAUDE.md/AGENTS.md}}. Versions: {{...}}. Do not touch: {{...}}.
## Example to follow
{{existing file/function}}
## Known pitfalls
- {{...}}
- Never edit/delete tests to make them pass; tell me if a test looks wrong.
## Critical instructions
1. Read before editing; do not guess APIs. 2. Smallest diff that meets done-when. 3. General solution, no hard-coding. 4. Run {{cmds}} and report. 5. Clean temp files. 6. If a check fails, find the root cause, fix it and re-run. Max 3 attempts, then report what blocks you. 7. Read only the files you need. Return changes, not whole files. Never skip checks to save tokens.
Task: {{...}}

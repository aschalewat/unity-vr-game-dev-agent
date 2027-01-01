# General engineering and task workflow

- Inspect first: Git status, `Packages/manifest.json`, `ProjectSettings/ProjectVersion.txt`, existing code and tests.
- Write a short plan before changes: goal, files, risks, acceptance criteria, verification command.
- One phase or feature at a time. Run the relevant check, report the result, then continue.
- Prefer native Claude Code tools. Do not add tools, packages or MCP servers for convenience.
- Keep diffs minimal and reversible. Do not reformat or regenerate files you were not asked to change.
- Unknown facts are marked `UNVERIFIED` with a safe fallback. Do not guess package versions or API names; read `Packages/manifest.json`, installed package docs or official Unity/Meta documentation.
- Definition of done: code, tests, docs updated; review findings resolved or formally accepted; evidence recorded.
- When blocked, state the blocker, the evidence, the options and the minimum decision needed from the human.
- Use British spelling in documentation and user-facing text.

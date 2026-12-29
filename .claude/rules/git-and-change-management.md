# Git and change management

- Work on a branch per phase or feature. Do not commit directly to `main` once a remote exists.
- Commit only when the human asks. Commit messages: imperative summary, then what and why.
- Never run force-push, `reset --hard`, `clean` or history rewrites without explicit human approval (settings deny them by default).
- Unity: commit `.meta` files with their assets. Never commit `Library/`, `Temp/`, `Obj/`, `Builds/`, `Logs/`, `UserSettings/`.
- Large binaries (audio, textures, models) need a decision on Git LFS before first commit. Ask; do not assume.
- Update `CHANGELOG.md` for user-visible changes and `docs/implementation-status.md` at each phase boundary.
- Do not stage `.claude/settings.local.json` or anything matching `.gitignore` secrets patterns.

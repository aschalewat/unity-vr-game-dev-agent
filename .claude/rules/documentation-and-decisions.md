---
paths:
  - "docs/**"
  - "README.md"
  - "CHANGELOG.md"
  - "CONTRIBUTING.md"
  - "templates/**"
---
# Documentation and decision records

- Documentation describes verified reality. Do not document a command you have not run, or mark it clearly as UNVERIFIED.
- Architecture decisions are ADRs in `docs/decisions/NNNN-title.md`: context, decision, alternatives, consequences, status. Superseded ADRs stay, with a pointer.
- Every command shown has its prerequisites, expected output, known limits and a recovery step.
- Keep docs in sync with files and settings; when a path or command changes, update docs in the same change.
- Use British spelling. Use relative links. Prefer short tables and numbered procedures.
- Record known limitations and NOT RUN items honestly. No marketing language.

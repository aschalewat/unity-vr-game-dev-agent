---
name: dependency-licence-review
description: Review dependencies, assets and plugins for licence, provenance and supply-chain risk.
---

# dependency-licence-review

## When to use
- New package, asset, plugin or MCP server; before a release.

## Inputs
- Candidate item or the full manifest.

## Procedure
1. Record name, version, source URL, publisher, licence, transitive dependencies and purpose.
2. Read the licence text from the package or asset page; record obligations (attribution, share-alike, no commercial use).
3. Check maintenance: last release, issue activity. Mark what you could not verify.
4. Inspect for network access, process execution, native binaries and editor scripts.
5. Check known vulnerabilities only with an available tool or source you can name; otherwise UNVERIFIED.
6. Fill the register in `docs/security/` and give a recommendation; flag open licence questions for human or legal review.

## Outputs
- Register rows
- Risk summary
- Recommendation

## Validation
- No licence statement was assumed; unknowns are flagged.

## References
- `templates/dependency-register.md`
- `templates/asset-register.md`

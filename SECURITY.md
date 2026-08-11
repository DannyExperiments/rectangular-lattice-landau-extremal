# Security policy

This repository contains no secrets and accepts no secret-bearing bug reports.
Do not submit credentials, private chat URLs, personal files, or unpublished
evidence through a public issue.

All workflow actions are pinned to immutable commit SHAs. Workflow permissions
are read-only, checkout credentials are not persisted, timeouts are explicit,
and no release or deployment credential is used. The evidence workflow uses
only repository bytes and standard-library tools; it performs no dependency
installation or network fetch. The PDF workflow uses a pinned LaTeX action.
The Lean workflow uses a pinned Lean action and checks only the declared finite
geometry scope.

Security or privacy concerns should be reported through GitHub's private
security-reporting channel when available.

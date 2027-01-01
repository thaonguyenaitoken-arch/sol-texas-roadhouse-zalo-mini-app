---
paths:
  - ".aidlc-pkg/**"
---

# AIDLC-R120-RELEASE

Canonical source: §17.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §17 — excerpt from the canonical spec

### 17.3 Agent-executed bootstrap and release contract

**Assets.** Release `vX.Y.Z` carries four assets:

- `aidlc-vX.Y.Z.zip`, holding `release-manifest.json`, `core/**`, `claude-code/**` (`CLAUDE.md`,
  `manifest.json`, `.claude/aidlc.json`, `.claude/rules/aidlc/**`, `.claude/skills/aidlc-*/**`), and
  `antigravity/**` (`manifest.json`, `.agents/aidlc.json`, `.agents/skills.json`, `.agents/rules/*.md`);
- `release-manifest.json`, a copy of the one in the zip;
- `SHA256SUMS`;
- `bootstrap.md`, the protocol, readable before anything is installed.

**Release manifest.** `release-manifest.json` carries `schema_version` (`1`), `version`,
`upstream_repository`, `forbidden_targets` (`README.md`), and `files`: one row per file with `source`,
`target`, `mode` (`copy` or `managed-block`), and `sha256`. `core/<p>` installs at
`.aidlc-pkg/core/<p>`; `claude-code/manifest.json` at `.aidlc-pkg/adapters/claude-code/manifest.json` and
`antigravity/manifest.json` at `.aidlc-pkg/adapters/antigravity/manifest.json`;
`claude-code/CLAUDE.md` into the managed block of `CLAUDE.md`; every other `claude-code/<p>` and
`antigravity/<p>` at `<p>` under the project root. A manifest that targets a forbidden path is invalid.

### 17.4 Cross-platform requirements

Windows is a first-class platform.

- Bootstrap behaves the same on every platform. Windows may use inline PowerShell 5.1 built-ins; no
  downloaded shell or PowerShell script is required.
- Do not assume Bash on Windows.
- Resolve home directories through native environment APIs.
- Use repository-relative `/` paths in artifacts and convert them for native filesystem access.
- Avoid Windows-forbidden and reserved file names, trailing spaces and dots, and case-only collisions.
- Use filename-safe timestamps without `:`.
- Do not depend on symlinks or Unix executable bits.
- Read LF and CRLF; repository policy should normalise Markdown to LF.
- Support Unicode and spaces in paths. Generated file names and IDs use portable ASCII; content may
  use UTF-8.

Writes use a validated sibling temporary file and atomic replacement. A Windows file lock triggers a
bounded retry and then a clear report, never a truncated original. Cross-machine concurrency uses Git
revisions, not filesystem locks. Approval digests use Git blobs normalised by repository policy, not
OS-dependent working-tree bytes. Onboarding, identity discovery, install, upgrade, and Git workflows
work on Windows without administrator rights and on macOS and Linux.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.

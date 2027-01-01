# Design Tokens — {{product}} FE look-and-feel

<!-- Applicability: Triggered by UI scope (spec §11.3). The CSS source of truth — mockups and
     production FE consume these exact tokens. This is the look-and-feel contract source
     referenced by `contracts/contract.md` § Kind: Frontend. Approved with the UI/UX Design gate.
     Class: Living. Language: en. Lives at `design/design-tokens.md`. -->

> {{Summary, at most five lines: the token source and relationship, where it stands, what happens
> next and who acts.}}

- **ID:** {{DESIGN-TOKENS}}
- **Type:** design-tokens
- **Readers:** Designer · PO/PM · SA · Tech Lead · Dev
- **Scope / Stage:** {{frontend}} · S7 Product / UI/UX Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{uiux-spec @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Token source

<!-- Measured against the Design System baseline in `project.md` (spec §6.2). A project consuming
     a published Design System points at the source and pins a version; it does not copy the
     values here. `consumed` and `extended` need no reason and pin the version `components.md`
     records under `Consumes:`. `forked` and `project-owned` against a declared baseline state the
     reason, named first in `uiux-spec.md` § Design System position. With baseline `none`,
     `project-owned` is the default and needs no reason. An empty section makes the S7 package
     incomplete. -->

| | |
|---|---|
| **Canonical source** | {{this project · or: `acme-ds` as described in `references/`}} |
| **Pinned at** | `{{acme-ds@2.1.0}}` · or `{{acme-ds@<full commit SHA>}}` when the source publishes no version — never a range or a branch |
| **Baseline** | {{`acme-ds@2.1.0` as recorded in `project.md` · or: none}} |
| **Relationship** | {{consumed · extended (project-local additions) · forked (state the reason) · project-owned (state the reason, unless baseline is none)}} |
| **Reason** | {{only for forked, or project-owned against a declared baseline — otherwise —}} |
| **Local additions** | {{tokens this project defines that the source does not — listed below and marked}} |
| **Recorded in** | `components.md` § Design System consumption |

## Color

| Token | Value | Use |
|---|---|---|
| `--color-bg` | {{#FFFFFF}} | page background |
| `--color-primary` | {{#1F5FBF}} | primary action |
| `--color-buy` | {{#...}} | buy side |
| `--color-danger` | {{#...}} | errors / sell side |

## Typography

| Token | Value |
|---|---|
| `--font-sans` | {{Inter}} |
| `--font-mono` | {{JetBrains Mono}} |
| `--text-base` | {{16px}} |

## Spacing · radius · motion

| Token | Value |
|---|---|
| `--space-1` | {{4px}} |
| `--radius` | {{8px}} |
| `--motion-fast` | {{120ms}} |

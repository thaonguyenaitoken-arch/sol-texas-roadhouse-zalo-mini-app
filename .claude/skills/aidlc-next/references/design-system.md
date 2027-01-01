# Design System

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Design System, when the scope has UI

The first time S7 runs where `project.md` records no Design System baseline,
ask for one before drafting: `<name>@<ref>` (a released version, or the full
commit SHA where none is published) or `none` with its reason — a complete
answer that blocks nothing. `design-tokens.md` then declares its relationship
to the baseline — `consumed`, `extended`, `forked` or `project-owned`; the last
two state their reason at the top of the S7 package. At S14c, a colour,
spacing or typography literal in changed code for which the declared token
source publishes a token is a finding for the Tech Lead, never a block.

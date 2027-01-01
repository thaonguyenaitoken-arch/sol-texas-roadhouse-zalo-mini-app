# Operations Runbook — {{component}}

<!-- Template guidance, never copied into the artifact: applicability — Core for every deployable
     component (spec §11.5). Lives at `operations/{{component}}-runbook.md`. Class: Living —
     edited in place through claim, draft, and promotion (§13.2); retired into `archive/` with
     `Freshness: Superseded` when the component retires (§11.11). Language: en. No fixed word
     budget; split by component before cutting content. Drafted from the infrastructure/NFR/
     operations design, updated from implementation, verified against UAT behavior, and published
     with the release. One document SRE approves and reads as a whole (§11.11): `Operate` ·
     `Monitor and observe` · `Troubleshoot` · `Recover and roll back`. Production execution stays
     SRE-owned (§1.1); this document equips the SRE handoff package. -->

> {{Summary ≤5 lines: what this component is operationally, current operational-readiness state,
> and what SRE still needs before handoff.}}

- **ID:** {{DOC-OPS-RUNBOOK-01}}
- **Type:** operations-runbook
- **Readers:** DevOps / SRE · SA · Tech Lead · Dev
- **Scope / Stage:** {{component}} · S17 publish (drafted S11–S13)
- **Status:** {{Draft | In review | Approved | Superseded}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{INFRA-DESIGN @ APPR-00 · NFR-001 @ APPR-00 · NFR-002 @ APPR-00 · SECURITY-RESILIENCE @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{UAT behavior · hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Operate

### Routine tasks

| Task | Cadence | Procedure |
|---|---|---|
| {{start / stop / restart}} | {{on demand}} | {{steps}} |
| {{rotate credentials}} | {{per policy}} | {{name-only reference to store}} |
| {{end-of-day reconciliation}} | {{daily}} | {{VSD settlement / margin sweep}} |

### Health & readiness

- **Health endpoints:** {{/healthz · /readyz}}
- **Expected steady state:** {{queue depth · session up · latency band}}
- **Cross-reference:** § Monitor and observe, for SLIs, alerts, and dashboards.

### Backup & restore

- **What is backed up:** {{datastore · config · FIX sequence state}}
- **Backup schedule / retention:** {{...}}
- **Restore procedure:** see § Recover and roll back (do not duplicate steps here).

### Maintenance

- {{planned windows · trading-halt awareness · dependency upgrades}}
- {{data retention / archival tasks}}

### Escalation

| Condition | First responder | Escalate to |
|---|---|---|
| {{P1 outage}} | {{on-call}} | {{SRE lead}} |
| {{data integrity risk}} | {{on-call}} | {{SA · SRE}} |

> Anything unverified at publish → Open — pending SRE. Do not fabricate production procedures.

## Monitor and observe

### SLIs / SLOs (from NFR)

| SLI | SLO | Source NFR |
|---|---|---|
| {{p95 order-submit latency}} | {{< 300 ms}} | {{NFR-001}} |
| {{availability}} | {{99.9%}} | {{NFR-002}} |
| {{FIX session uptime}} | {{no gap during trading hours}} | {{NFR-005}} |

### Dashboards

- {{link / panel references — component overview · FIX gateway · datastore}}
- {{golden signals: latency · traffic · errors · saturation}}

### Alerts

| Alert | Condition | Severity | Action |
|---|---|---|---|
| {{HighLatency}} | {{p95 > SLO 5 min}} | {{P2}} | {{§ Troubleshoot — latency}} |
| {{FixSessionDown}} | {{session logged out in trading hours}} | {{P1}} | {{§ Recover and roll back}} |
| {{MarginCheckErrors}} | {{error rate > {{x}}}} | {{P1}} | {{§ Troubleshoot}} |

### On-call

- **Rotation:** {{team · schedule}} — production on-call owned by SRE.
- **Trace/log locations:** {{tracing backend · log index · correlation ID field}}
- **Escalation path:** see § Operate — Escalation.

## Troubleshoot

### Symptom → diagnosis → remediation

| Symptom | Likely cause | Diagnosis | Remediation |
|---|---|---|---|
| {{orders stuck PENDING}} | {{FIX session down}} | {{check session heartbeat / logs}} | {{re-establish session; gap-fill}} |
| {{422 margin failures spike}} | {{stale margin data}} | {{compare feed timestamp}} | {{refresh feed; escalate if persists}} |
| {{high p95 latency}} | {{datastore saturation}} | {{check connection pool / slow queries}} | {{scale / tune; see § Monitor and observe}} |

### Known failure modes

- {{trading-halt handling · venue rejects · duplicate ClOrdID · settlement mismatch}}
- {{carried known issues reference `release-notes.md` § Known issues}}

### Log & trace locations

- **Logs:** {{index / path · relevant log level}}
- **Traces:** {{backend · correlation/order ID field}}
- **Metrics:** {{dashboard link — see § Monitor and observe}}

### When to escalate

- {{data integrity risk · repeated P1 · unknown root cause}} → escalate per § Operate —
  Escalation; capture a postmortem after any production incident.
- {{unverified remediation}} → Open — pending SRE.

## Recover and roll back

### Objectives (from NFR / availability-DR)

- **RTO:** {{≤ 30 min}} — source {{NFR-002}}
- **RPO:** {{≤ 5 min}} — source {{NFR-002}}
- Do not restate DR norms; cite the security and resilience design and `NFR-NN`.

### Component recovery

1. {{restore service from last-good image at pinned SHA}}
2. {{restore configuration and feature-flag state for the release}}
3. {{re-establish FIX session / dependencies; verify sequence state}}

### Data recovery

1. {{restore datastore from backup to the RPO point}}
2. {{replay / reconcile — settlement, margin, order state}}
3. {{verify integrity against reconciliation checks}}

### Rollback procedure

- **Rollback target:** {{prior activated composition — from the activation event's rollback target}}
- **Steps:** {{ordered revert incl. migration back-out}}
- **Migration back-out:** {{how each applied migration is reversed or forward-fixed}}

### Verification

- [ ] {{health / readiness green}}
- [ ] {{data integrity checks pass}}
- [ ] {{RTO/RPO met and recorded}}

> Production rollback is SRE-owned; a Hotfix on an older production composition does
> not move project mainstream backward (§14.1). Unverified steps → Open — pending SRE.

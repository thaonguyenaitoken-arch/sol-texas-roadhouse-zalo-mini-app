# Infrastructure Design — {{scope}}

<!-- Applicability: Triggered by infrastructure/topology scope (spec §11.3, §11.6, S13). IaC
     approach, UAT topology, deployment architecture, and network/security topology.
     Infra/topology impact requires SA approval through Technical Design (§5.1, §5.2). References
     `ops/` repos. Class: Living. Language: en. Lives at
     `design/infrastructure-design.md`. -->

> {{Summary, at most five lines: what topology this covers, where it stands, what happens next
> and who acts.}}

- **ID:** {{INFRASTRUCTURE-DESIGN}}
- **Type:** infrastructure-design
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S13 Infrastructure Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{nfr @ APPR-00 · application-design @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## IaC approach

- **Tooling:** {{Terraform modules in `ops/infra/` · Helm charts in `ops/ci-cd/`}}
- **Environments:** {{dev · UAT · (prod owned by SRE)}}
- **State / secrets:** {{remote state · secret refs, never inline}}

## UAT topology

```mermaid
flowchart LR
  lb[ingress + TLS] --> web
  web --> ordersvc[order-svc]
  ordersvc --> marginsvc[margin-svc]
  ordersvc --> db[(order-db)]
  ordersvc --> fix[FIX gateway]
```

## Deployment architecture

| Concern | Approach |
|---|---|
| {{runtime}} | {{Kubernetes namespace per env}} |
| {{release}} | {{rolling; SRE owns prod promotion}} |
| {{config}} | {{ConfigMap + sealed secrets}} |

## Network / security topology

- {{On-prem VPC · egress to VSD gateway allow-listed · mTLS between services}}
- {{Data residency: on-prem (VN)}}

## Open

- {{Prod topology handoff to SRE — Open — pending SRE}}

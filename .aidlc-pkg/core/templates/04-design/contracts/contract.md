# Contract — {{name}}

<!-- Applicability: Triggered by any interface scope this project exposes or consumes — REST,
     async/event, RPC, GraphQL, data, message/queue, FIX, frontend, or infrastructure (spec §11.3,
     §11.6, §12, §6.2). One contract template with a section per kind, replacing the nine former
     contract-<kind> templates (spec §11.11 merge rule). Markdown is canonical; native projections
     (OpenAPI / AsyncAPI / Protobuf / GraphQL SDL / JSON Schema / Avro / DDL / FIX dictionary /
     Terraform module interface / Helm values schema) are GENERATED from it (§12) into the
     component repo that implements the contract, never into the Hub (spec §10: the Hub holds no
     JSON or YAML), and never hand-edited. Delete the `## Kind: …` sections that do not apply to this contract. Class:
     Living. Language: en. Lives at `contracts/{{name}}.md`.

     A `CTR-NN` says what is approved. An operation as it runs on PROD today is a store Contract
     (`CT-NN`, project context store): cite it for current behaviour, never restate it; a `CT-NN` is
     not a `CTR-NN` (spec §11.9.1, §13.4). -->

> {{Summary, at most five lines: what this contract is, which kind(s) it carries, where it stands,
> what happens next and who acts.}}

- **ID:** {{CTR-NN}}
- **Type:** contract
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S8 Application Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-00x @ APPR-00 · ENT-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Contract metadata (shared wrapper)

- **Kind:** {{one or more of rest | async | message | rpc | graphql | data | fix | frontend | infrastructure — comma-separated if this contract exposes more than one}}
- **Contract version:** {{v1}}   <!-- semver; bump on any change -->
- **Owner:** {{Project SA · or Designer / FE Tech Lead for a frontend contract}}
- **Provider / Counterparty:** {{components/order-svc · or HOSE | HNX | broker for a FIX contract}}
- **Breaking-change policy:** {{expand-and-contract · N-1 window · deprecation notice}} — stated
  once, here, for the whole contract; a `## Kind:` section below states its own policy only where
  it differs from this default (§11.11 rule 7, one fact, one place).
- **Pinned revisions:** {{consumers pin this blob SHA in their link.md}}

A contract never names a screen: the screen → contract edge is authored in the view model's
binding table (`uiux-spec.md` § View models), not here (§4, §5).

<!-- Delete every `## Kind: …` section below that does not apply to this contract. Every field
     table below carries a Source column: `ENT-xx.field`, `derived: {{rule}}`, or `—` (transport
     only) — never a restated business meaning (§11.11 rule 7). Request/response JSON is illustrative; the
     field table is normative. -->

## Kind: REST

- **Native projection:** GENERATED OpenAPI → `components/{{order-svc}}/{{order-api}}.openapi.yaml` — never hand-edited
<!-- Breaking-change policy for this kind only if it differs from the wrapper default above. -->

### Resources & operations

#### POST /orders
- **Purpose:** {{place a securities order via FIX-backed gateway}}

| Field | In | Type | Source |
|---|---|---|---|
| {{account_id}} | request | uuid | {{ENT-02.id}} |
| {{side}} | request | enum(BUY,SELL) | {{ENT-01.side}} |
| {{qty}} | request | integer | {{ENT-01.qty}} |
| {{symbol}} | request | string | {{ENT-03.symbol}} |
| {{id}} | response | uuid | {{derived: generated on create}} |
| {{status}} | response | enum | {{ENT-01.status}} |

- **Request (illustrative):** `{ "account_id": "uuid", "side": "BUY|SELL", "qty": 100, "symbol": "VNM" }`
- **Response 201 (illustrative):** `{ "id": "uuid", "status": "PENDING" }`
- **Errors:** `400` {{validation}} · `409` {{duplicate/idempotency}} · `401` {{auth}} · `422` {{margin check}}

#### GET /orders/{id}
{{repeat — one field table per operation, each row citing its Source; keep field names identical
to the data-model ENT-NN}}

### Compatibility notes
{{What a consumer may rely on; what may change without a major bump.}}

## Kind: Async / Event

- **Native projection:** GENERATED AsyncAPI → `components/{{order-svc}}/{{order-events}}.asyncapi.yaml` — never hand-edited
<!-- Breaking-change policy for this kind only if it differs from the wrapper default above; the
     usual default here is additive fields only · new event version topic · deprecation window. -->

### Channel / topic

- **Channel:** {{orders.executed}} · **Transport:** {{Kafka | NATS}} · **Delivery:** {{at-least-once}}
- **Ordering / partition key:** {{account_id}} · **Retention:** {{7d}}

### Event: {{OrderExecuted}}
- **Trigger:** {{when a FIX execution report is received}}

| Field | Type | Source |
|---|---|---|
| {{order_id}} | uuid | {{ENT-01.id}} |
| {{fill_qty}} | integer | {{ENT-04.qty}} |
| {{price}} | decimal | {{ENT-04.price}} |
| {{executed_at}} | timestamp | {{derived: set when the execution report is received}} |

- **Payload (illustrative):** `{ "order_id": "uuid", "fill_qty": 100, "price": "…", "executed_at": "…" }`
- **Idempotency key:** {{order_id + seq}}

### Compatibility notes
{{Consumers must tolerate unknown fields; enumerate guaranteed fields.}}

## Kind: Message / Queue

<!-- Point-to-point request/reply or work queues — distinct from the broadcast event streams of
     Kind: Async / Event. -->

- **Native projection:** GENERATED {{schema | AsyncAPI}} → `components/{{order-svc}}/{{settlement-cmd}}.schema.json` — never hand-edited
<!-- Breaking-change policy for this kind only if it differs from the wrapper default above; the
     usual default here is additive fields · new message version · dead-letter on unknown type. -->

### Queue / destination

- **Destination:** {{settlement.commands}} · **Transport:** {{RabbitMQ | IBM MQ}} · **Pattern:** {{command / RPC-over-queue}}
- **Delivery:** {{at-least-once}} · **Ordering:** {{FIFO per account}} · **Dead-letter:** {{settlement.dlq}}

### Message: {{SettleTrade}}
- **Direction:** {{request}} · **Reply (if any):** {{SettleTradeResult on reply-to}}

| Field | Type | Source |
|---|---|---|
| {{trade_id}} | uuid | {{ENT-05.id}} |
| {{account_id}} | uuid | {{ENT-02.id}} |
| {{amount}} | decimal | {{ENT-05.amount}} |

- **Payload (illustrative):** `{ "trade_id": "uuid", "account_id": "uuid", "amount": "…" }`
- **Idempotency key:** {{trade_id}} · **TTL:** {{...}}

### Compatibility notes
{{Redelivery/idempotency expectations; poison-message handling.}}

## Kind: RPC

- **Native projection:** GENERATED Protobuf → `components/{{order-svc}}/{{pricing}}.proto` — never hand-edited
<!-- Breaking-change policy for this kind only if it differs from the wrapper default above; the
     usual default here is never renumber fields · reserved deprecated tags · new method not
     breaking. -->

### Service methods

#### {{GetQuote}}

| Field | In | Proto tag | Type | Source |
|---|---|---|---|---|
| {{symbol}} | request | {{1}} | string | {{ENT-03.symbol}} |
| {{side}} | request | {{2}} | enum | {{ENT-01.side}} |
| {{price}} | response | {{1}} | string | {{ENT-06.price}} |
| {{as_of}} | response | {{2}} | timestamp | {{derived: set when the quote is priced}} |

- **Request (illustrative):** `{ symbol: string, side: enum }`
- **Response (illustrative):** `{ price: string, as_of: timestamp }`
- **Errors / status codes:** {{NOT_FOUND · INVALID_ARGUMENT · DEADLINE_EXCEEDED}}
- **Deadline / retry policy:** {{p99 budget · idempotent?}}

{{repeat — one field table per method; tags are stable and never renumbered}}

### Compatibility notes
{{Field-number stability rules; streaming semantics if any.}}

## Kind: GraphQL

- **Native projection:** GENERATED GraphQL SDL → `components/{{order-svc}}/{{portfolio}}.graphql` — never hand-edited
<!-- Breaking-change policy for this kind only if it differs from the wrapper default above; the
     usual default here is additive types/fields · @deprecated before removal · no field-type
     change. -->

### Types & operations

- **Query:** {{portfolio(accountId: ID!): Portfolio}}
- **Mutation:** {{placeOrder(input: OrderInput!): OrderResult}}
- **Subscription:** {{orderStatus(id: ID!): OrderStatus}}

### Type: {{Portfolio}}

| Field | Type | Nullable | Source |
|---|---|---|---|
| {{accountId}} | ID! | no | {{ENT-02.id}} |
| {{balance}} | Float! | no | {{ENT-02.balance}} |
| {{positions}} | [Position!]! | no | {{ENT-07.* — one row per position}} |

{{repeat — one field table per type; note pagination where it applies}}

### Compatibility notes
{{Deprecation policy; query-cost / depth limits.}}

## Kind: Data

<!-- A published dataset, table, or feed that consumers depend on (spec §6.2 data variant). -->

- **Native projection:** GENERATED {{Avro schema | JSON Schema | DDL}} → `components/{{order-svc}}/{{settlement}}.avsc` — never hand-edited
<!-- Breaking-change policy for this kind only if it differs from the wrapper default above; the
     usual default here is additive columns · no type narrowing · versioned dataset on break. -->

### Dataset

- **Name / location:** {{settlement.daily_positions}} · **Format:** {{Parquet | table}}
- **Grain / primary key:** {{account_id + trade_date}} · **Refresh:** {{daily T+1}}
- **Classification:** {{sensitive / regulated — triggers Architecture Assurance (§4.5)}}

### Schema
| Column | Type | Nullable | Constraint | Source |
|---|---|---|---|---|
| {{account_id}} | {{uuid}} | no | PK | {{ENT-02.id}} |
| {{custody_fee}} | {{decimal(18,2)}} | no | >= 0 | {{derived: fee schedule per BR-0x}} |

### Quality & compatibility
{{Row-count / freshness expectations; null/uniqueness invariants; deprecation path.}}

## Kind: FIX

<!-- Order/execution gateways to exchanges, brokers, or the VSD — a securities-domain core
     contract type; regulated, so this kind normally makes the gate Architecture Assurance
     Required (§4.5). -->

- **Native projection:** GENERATED FIX dictionary → `components/{{order-svc}}/{{venue}}.fix-dictionary.xml` — never hand-edited
- **Breaking-change policy for this kind (differs from the wrapper default):** {{coordinate with venue · versioned session · no silent tag reuse}}

### Session

- **FIX version:** {{FIX.4.4}} · **SenderCompID / TargetCompID:** {{BROKER / HOSE}}
- **Heartbeat / seq reset:** {{30s / …}} · **Environment:** {{UAT venue endpoint}}

### Messages in scope
| MsgType | Name | Direction | Key tags | Source |
|---|---|---|---|---|
| {{D}} | NewOrderSingle | out | {{11 ClOrdID · 55 Symbol · 54 Side · 38 OrderQty · 44 Price}} | {{ENT-01.id, .side, .qty · ENT-03.symbol}} |
| {{8}} | ExecutionReport | in | {{37 OrderID · 39 OrdStatus · 150 ExecType · 32 LastQty}} | {{ENT-01.status · ENT-04.qty}} |
| {{F}} | OrderCancelRequest | out | {{41 OrigClOrdID}} | {{ENT-01.id}} |

### Custom / venue-specific tags
{{tag number · name · meaning · required — for any non-standard fields}}

### Compatibility & conformance
{{Venue certification reference; reject handling; recovery on gap-fill.}}

## Kind: Frontend

<!-- A composite contract: it does not define a network wire format. There is no single generated
     native projection for this kind (§12); its authority is the referenced artifacts. The
     screen → contract edge is authored once, in `uiux-spec.md` § View models' binding table
     (`Bound to: CTR-NN §op.field`) — this Kind never re-authors it; it only pins what this
     frontend consumes (§4, §5). Approver note: the UI/UX approver (Designer or PO/PM, §4.3)
     co-approves alongside Project SA for any consumed backend contract. -->

- **Native projection:** none — composite; authority is the referenced artifacts (§12)
- **Breaking-change policy for this kind (differs from the wrapper default):** {{token changes are versioned · consumed API bumps propagate here}}

### Pinned (references, not copies)

| Surface concern | Pinned at |
|---|---|
| Look & feel tokens | `design/design-tokens.md` @ {{SHA}} |
| Screens, view models & bindings | `design/uiux-spec.md` @ {{SHA}} |
| Backend contracts this frontend consumes | {{CTR-01 REST @ SHA · CTR-04 GraphQL @ SHA}} |

### Compatibility notes
{{Which token/API changes force an FE update; accessibility/interaction baseline (see `uiux-spec.md` § Interaction & accessibility).}}

## Kind: Infrastructure

<!-- A contract another team or component consumes from the platform (spec §6.2 infra variant).
     Infra/topology impact requires SA approval (§5.2). -->

- **Native projection:** GENERATED {{Terraform module interface | Helm values schema}} → `ops/infra/{{module}}/…` — never hand-edited
- **Breaking-change policy for this kind (differs from the wrapper default):** {{additive resources · versioned module inputs · coordinated cutover on break}}

### Provided interface

| Resource / input | Type | Contract |
|---|---|---|
| {{message queue}} | {{RabbitMQ vhost}} | {{name, credentials via secret ref}} |
| {{ingress host}} | {{DNS + TLS}} | {{hostname, cert policy}} |
| {{DB instance}} | {{Postgres}} | {{connection secret ref, version}} |

### Guarantees & constraints
- **SLOs / capacity:** {{throughput · IOPS · retention — link NFR-NN}}
- **Access / network policy:** {{who may connect; egress rules; data residency (on-prem)}}

### Compatibility notes
{{Which changes require consumer redeploy; deprecation window for module inputs.}}

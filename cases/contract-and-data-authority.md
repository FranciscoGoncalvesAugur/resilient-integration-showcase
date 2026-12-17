# Contract and data-authority boundary

## Problem

An integration becomes misleading when “request accepted”, “provider accepted” and “delivered” are represented by one status. It becomes unsafe when the producer, transport and consumer can each overwrite the same fact.

## Bounded contract

The synthetic flow starts with an authorized `SubmissionIntent`. The producer owns the intention and its stable `event_id`. The consumer owns processing and the local effect. An external provider, if introduced, would own provider acceptance and delivery observations.

| Fact | Authority | Meaning |
| --- | --- | --- |
| `intent_recorded` | producer | The business intention was durably accepted by its owner. |
| `consumer_processed` | consumer | The bounded consumer effect was committed. |
| `provider_accepted` | provider adapter | A provider acknowledged submission; delivery is not implied. |
| `delivered` | provider observation | A delivery observation was received and correlated. |

The idempotency key is `(tenant_id, consumer_id, event_id)`. The payload digest is stored with the key. A replay with the same digest returns the original result; reuse of the key with different content is a conflict. A different `event_id` represents a different intention and is processed independently.

## Acceptance criteria

- ten sequential deliveries of one event produce one effect;
- two concurrent deliveries of one event produce one effect;
- changing content while retaining the same key is rejected;
- the same `event_id` in another tenant is independent;
- a new intention is accepted;
- removing the idempotency boundary makes the replay assertions fail.

## Limits

This case intentionally stops before queues, durable storage and cloud deployment. Those require separate evidence of conditional writes, crash recovery, redrive, reconciliation and operational observation.

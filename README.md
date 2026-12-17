# Resilient Integration Showcase

Public-facing, synthetic evidence for two engineering claims:

1. an integration contract must distinguish business intent, technical acceptance and observable outcome;
2. retries and concurrent deliveries of the same event must not duplicate the authorized business effect.

The repository is intentionally small. It contains a bounded case, an independently runnable Python demonstration and its verification report. It does not contain private project code, customer data, infrastructure identifiers or production results.

## Inspect the evidence

```bash
python3 -m unittest -v demonstrations/test_idempotent_consumer.py
```

Then read:

- `cases/contract-and-data-authority.md`
- `verification/result.md`
- `EVIDENCE-MANIFEST.yaml`

## What this supports

- defining explicit ownership and lifecycle semantics for integration data;
- implementing a deterministic idempotency boundary;
- testing replay, concurrency, payload conflict, tenant separation and distinct intentions.

## What this does not support

This demonstration does not prove deployment to AWS, operation at scale, exactly-once transport, availability, a customer implementation or production use. It uses an in-memory store and a synthetic domain.

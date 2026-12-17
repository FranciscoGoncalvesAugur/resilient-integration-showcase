# Verification result

The public candidate is accepted locally only when all five tests pass:

- ten sequential replays produce one effect;
- two concurrent deliveries produce one effect;
- conflicting content for the same idempotency key is rejected;
- a distinct intention produces a second effect;
- an event outside the trusted tenant scope is rejected.

## Local execution

- reviewed: 2026-12-16
- command: `python3 -m unittest -v demonstrations/test_idempotent_consumer.py`
- result: 5/5 PASS
- duration reported by runner: 0.003 s
- environment: local laboratory, process-local in-memory implementation

This is a reproducible local execution receipt. It is not independent certification and does not extend the scope beyond the limitations in `DISCLOSURE.md`.

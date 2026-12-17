"""Synthetic, process-local idempotent consumer used only for public evidence."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from json import dumps
from threading import Lock
from typing import Any


@dataclass(frozen=True)
class Event:
    tenant_id: str
    consumer_id: str
    event_id: str
    payload: dict[str, Any]

    @property
    def key(self) -> tuple[str, str, str]:
        return (self.tenant_id, self.consumer_id, self.event_id)

    @property
    def digest(self) -> str:
        canonical = dumps(self.payload, sort_keys=True, separators=(",", ":"))
        return sha256(canonical.encode("utf-8")).hexdigest()


class PayloadConflict(ValueError):
    pass


class IdempotentConsumer:
    def __init__(self, allowed_tenant: str):
        self.allowed_tenant = allowed_tenant
        self._lock = Lock()
        self._receipts: dict[tuple[str, str, str], tuple[str, str]] = {}
        self.effects: list[str] = []

    def consume(self, event: Event) -> str:
        if event.tenant_id != self.allowed_tenant:
            raise PermissionError("tenant outside the trusted consumer scope")

        with self._lock:
            previous = self._receipts.get(event.key)
            if previous:
                previous_digest, receipt = previous
                if previous_digest != event.digest:
                    raise PayloadConflict("idempotency key reused with different content")
                return receipt

            effect = f"effect:{event.tenant_id}:{event.event_id}"
            receipt = f"receipt:{event.tenant_id}:{event.consumer_id}:{event.event_id}"
            self.effects.append(effect)
            self._receipts[event.key] = (event.digest, receipt)
            return receipt

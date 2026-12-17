import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from idempotent_consumer import Event, IdempotentConsumer, PayloadConflict


def event(event_id="evt-1", payload=None, tenant="tenant-a"):
    return Event(tenant, "integration-consumer", event_id, payload or {"action": "submit", "value": 1})


class ConsumerEvidenceTest(unittest.TestCase):
    def test_ten_replays_produce_one_effect(self):
        consumer = IdempotentConsumer("tenant-a")
        receipts = [consumer.consume(event()) for _ in range(10)]
        self.assertEqual(1, len(set(receipts)))
        self.assertEqual(1, len(consumer.effects))

    def test_concurrent_delivery_produces_one_effect(self):
        consumer = IdempotentConsumer("tenant-a")
        with ThreadPoolExecutor(max_workers=2) as pool:
            receipts = list(pool.map(consumer.consume, [event(), event()]))
        self.assertEqual(1, len(set(receipts)))
        self.assertEqual(1, len(consumer.effects))

    def test_conflicting_payload_is_rejected(self):
        consumer = IdempotentConsumer("tenant-a")
        consumer.consume(event(payload={"value": 1}))
        with self.assertRaises(PayloadConflict):
            consumer.consume(event(payload={"value": 2}))
        self.assertEqual(1, len(consumer.effects))

    def test_distinct_intention_is_accepted(self):
        consumer = IdempotentConsumer("tenant-a")
        consumer.consume(event("evt-1"))
        consumer.consume(event("evt-2"))
        self.assertEqual(2, len(consumer.effects))

    def test_wrong_tenant_is_rejected(self):
        consumer = IdempotentConsumer("tenant-a")
        with self.assertRaises(PermissionError):
            consumer.consume(event(tenant="tenant-b"))
        self.assertEqual([], consumer.effects)


if __name__ == "__main__":
    unittest.main()

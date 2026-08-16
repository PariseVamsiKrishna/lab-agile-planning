import unittest

from counter_service import CounterService


class FakeRedis:
    def __init__(self, data=None):
        self._data = data if data is not None else {}

    def get(self, name):
        return self._data.get(name)

    def set(self, name, value):
        self._data[name] = str(value)

    def incr(self, name):
        current = int(self._data.get(name, "0"))
        current += 1
        self._data[name] = str(current)
        return current


class CounterServiceTest(unittest.TestCase):
    def test_counter_starts_at_zero_when_missing(self):
        service = CounterService(redis_client=FakeRedis())
        self.assertEqual(service.get_count(), 0)

    def test_counter_persists_across_service_restart(self):
        persistent_store = FakeRedis()

        service = CounterService(redis_client=persistent_store)
        service.increment()
        service.increment()

        restarted_service = CounterService(redis_client=persistent_store)
        self.assertEqual(restarted_service.get_count(), 2)


if __name__ == "__main__":
    unittest.main()

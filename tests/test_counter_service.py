import unittest

from service.counter_service import CounterService


class CounterServiceTests(unittest.TestCase):
    def test_counter_starts_at_zero(self):
        counter = CounterService()

        self.assertEqual(counter.get_current_value(), 0)

    def test_get_current_value_after_two_increments(self):
        counter = CounterService()
        counter.increment()
        counter.increment()

        self.assertEqual(counter.get_current_value(), 2)


if __name__ == "__main__":
    unittest.main()

"""Unit tests for the strategy functions in main.py (stdlib unittest)."""
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("botmain", os.path.join(ROOT, "main.py"))
bot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bot)


def series(start, step, n=30):
    return [start * (1 + step) ** i for i in range(n)]


class TestScoring(unittest.TestCase):
    def test_too_short(self):
        self.assertIsNone(bot.blended_return([1.0, 2.0]))

    def test_rising_positive_falling_negative(self):
        self.assertGreater(bot.blended_return(series(100, 0.01)), 0)
        self.assertLess(bot.blended_return(series(100, -0.01)), 0)

    def test_exposure_scale(self):
        self.assertEqual(bot.exposure_scale(-0.05), 1.0)
        self.assertEqual(bot.exposure_scale(0.02), 0.60)
        self.assertEqual(bot.exposure_scale(0.10), 0.35)


class TestTargets(unittest.TestCase):
    def setUp(self):
        # A weakest ... G strongest.
        self.history = {s: series(100, -0.01 + 0.004 * i)
                        for i, s in enumerate("ABCDEFG")}

    def test_holds_weakest_four(self):
        weights = bot.target_weights(self.history, set(), 0.25)
        self.assertEqual(sorted(weights), ["A", "B", "C", "D"])

    def test_weights_capped_and_scaled(self):
        weights = bot.target_weights(self.history, set(), 0.25)
        self.assertTrue(all(0 < w <= 0.25 for w in weights.values()))

    def test_hysteresis_keeps_rank5(self):
        weights = bot.target_weights(self.history, {"E"}, 0.25)
        self.assertIn("E", weights)
        self.assertNotIn("D", weights)

    def test_no_history_no_targets(self):
        self.assertEqual(bot.target_weights({}, set(), 0.25), {})


if __name__ == "__main__":
    unittest.main()

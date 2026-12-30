import unittest
from fractions import Fraction

from gongwen_lab import (
    acceptance_rate, all_variant_bounds, bigram_gain, crossed_share,
    discordance, excluded_config_range, leader_stats, loco_width,
    prompts_per_case, smallest_common_denominator,
)


class TestGongwen(unittest.TestCase):
    def test_prompts_per_case(self):
        self.assertEqual(prompts_per_case(), Fraction(4))

    def test_crossed_share(self):
        self.assertEqual(crossed_share(), Fraction(5, 12))

    def test_bigram_pp(self):
        self.assertEqual(bigram_gain()["pp"], Fraction(275, 1000))

    def test_bigram_error_reduction(self):
        self.assertEqual(bigram_gain()["error_reduction"],
                         Fraction(275, 442))

    def test_smallest_denominator(self):
        self.assertEqual(smallest_common_denominator(), (120, 67, 100))

    def test_acceptance(self):
        self.assertEqual(acceptance_rate(), Fraction(37, 45))

    def test_all_variant_bounds_contain_observed(self):
        b = all_variant_bounds()
        self.assertEqual(b["failures"], 192)
        self.assertLessEqual(b["min_all_pass"], 159)
        self.assertLessEqual(159, b["max_all_pass"])

    def test_independent_below_observed(self):
        b = all_variant_bounds()
        self.assertLess(b["independent_rate"], b["observed_rate"])

    def test_failures_per_failed_combo(self):
        self.assertEqual(all_variant_bounds()["failures_per_failed_combo"],
                         Fraction(64, 37))

    def test_leader_rates(self):
        rates = leader_stats()["rates"]
        self.assertEqual(rates[0], Fraction(119, 120))
        self.assertEqual(rates[2], Fraction(37, 40))

    def test_rest_mean(self):
        self.assertEqual(leader_stats()["rest_total"], 541)
        self.assertEqual(leader_stats()["rest_mean"], Fraction(541, 6))

    def test_discordance_total_pairs(self):
        d = discordance()
        self.assertEqual(d["total_pairs"], 4320)
        self.assertEqual(d["rate"], Fraction(503, 4320))
        self.assertLess(d["rate"], d["independent_rate"])

    def test_excluded_range(self):
        lo, hi = excluded_config_range()
        self.assertEqual(lo, Fraction(37, 50))
        self.assertEqual(hi, Fraction(21, 25))

    def test_loco_width(self):
        self.assertEqual(loco_width(), Fraction(94, 1000))


if __name__ == "__main__":
    unittest.main()

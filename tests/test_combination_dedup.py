import unittest

from scripts.mining.construct_diversified import combination_signature


class CombinationDedupTests(unittest.TestCase):
    def test_common_positive_scale_and_order_do_not_create_new_signal(self):
        original = [{'source_id': 'a', 'risk_weight': 1},
                    {'source_id': 'b', 'risk_weight': -2}]
        scaled = [{'source_id': 'b', 'risk_weight': -8},
                  {'source_id': 'a', 'risk_weight': 4}]
        self.assertEqual(combination_signature(original), combination_signature(scaled))

    def test_reversing_signal_remains_distinct(self):
        original = [{'source_id': 'a', 'risk_weight': 1}]
        reversed_signal = [{'source_id': 'a', 'risk_weight': -1}]
        self.assertNotEqual(combination_signature(original), combination_signature(reversed_signal))


if __name__ == '__main__':
    unittest.main()

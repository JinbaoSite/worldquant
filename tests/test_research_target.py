import unittest
from unittest.mock import Mock, patch

import scripts.research.research_five as research


class ResearchTargetTests(unittest.TestCase):
    def finalize_with_count(self, count):
        state = {str(i): {'alpha': {'id': str(i), 'status': 'ACTIVE'}}
                 for i in range(count)}
        entry = {'candidate': {'slug': 'new'},
                 'alpha': {'id': 'new', 'status': 'UNSUBMITTED'}}
        state['new'] = entry
        client = Mock()
        client.submit.return_value = {'id': 'new', 'status': 'ACTIVE'}
        with patch.object(research, 'TARGET', 10), \
                patch.object(research, 'eligible', return_value=True), \
                patch.object(research, 'outputs'), \
                patch.object(research.rc, 'save'), \
                patch.object(research.rc, 'report'), \
                patch.object(research.rc, 'log'):
            research.finalize(entry, state, client)
        return entry, client

    def test_ten_target_continues_after_five(self):
        entry, client = self.finalize_with_count(5)
        client.submit.assert_called_once_with('new')
        self.assertEqual(entry['stage'], 'active')

    def test_ten_target_stops_at_ten(self):
        entry, client = self.finalize_with_count(10)
        client.submit.assert_not_called()
        self.assertEqual(entry['stage'], 'backtest_passed')


if __name__ == '__main__':
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import DEFAULT_SETTINGS, BrainError
from scripts.research.research_round import eligible, render
from scripts.research.research_campaign import pending_ids, finalize, refresh_pending


class ResearchTests(unittest.TestCase):
    def test_pending_ids_exclude_confirmed_and_rejected(self):
        state = {'p': {'stage': 'submission_pending', 'alpha': {'id': 'p', 'status': 'UNSUBMITTED'}},
                 'a': {'stage': 'submission_pending', 'alpha': {'id': 'a', 'status': 'ACTIVE'}},
                 'f': {'stage': 'submission_failed', 'alpha': {'id': 'f', 'status': 'UNSUBMITTED'}}}
        self.assertEqual(pending_ids(state), {'p'})

    def test_pending_submission_reserves_last_target_slot(self):
        entry = {'stage': 'simulated', 'alpha': {'id': 'new', 'status': 'UNSUBMITTED'}}
        state = {'new': entry, 'pending': {'stage': 'submission_pending', 'alpha': {'id': 'pending'}}}
        client = Mock()
        with patch('scripts.research.research_campaign.refresh_pending'), patch('scripts.research.research_campaign.save'), patch('scripts.research.research_campaign.report'), patch('scripts.research.research_campaign.active_ids', return_value=set(range(49))):
            finalize(entry, state, client, 50)
        client.submit.assert_not_called()
        self.assertEqual(entry['stage'], 'not_submitted')

    def test_pending_recovery_queries_without_resubmitting(self):
        entry = {'stage': 'submission_pending', 'candidate': {'slug': 'test'}, 'alpha': {'id': 'p'}}
        client = Mock()
        client.get_alpha.return_value = {'id': 'p', 'status': 'ACTIVE'}
        with patch('scripts.research.research_campaign.save'), patch('scripts.research.research_campaign.report'), patch('scripts.research.research_campaign.log'):
            refresh_pending({'p': entry}, client)
        client.submit.assert_not_called()
        self.assertEqual(entry['stage'], 'active')

    def test_rate_limit_cooldown_defers_without_post(self):
        entry = {'stage': 'simulated', 'alpha': {'id': 'new', 'status': 'UNSUBMITTED'}}
        client = Mock()
        with patch('scripts.research.research_campaign.refresh_pending'), patch('scripts.research.research_campaign.save'), patch('scripts.research.research_campaign.report'), patch('scripts.research.research_campaign.active_ids', return_value=set()), patch('scripts.research.research_campaign.eligible', return_value=True), patch('scripts.research.research_campaign.submission_cooldown_remaining', return_value=60):
            finalize(entry, {'new': entry}, client, 50)
        client.submit.assert_not_called()
        self.assertEqual(entry['stage'], 'awaiting_submission_capacity')

    def test_poll_throttle_preserves_accepted_submission(self):
        entry = {'stage': 'simulated', 'candidate': {'slug': 'test'}, 'alpha': {'id': 'new', 'status': 'UNSUBMITTED'}}
        client = Mock()
        client.get_alpha.return_value = {'id': 'new', 'status': 'UNSUBMITTED'}
        def submit(aid):
            client.event({'event': 'submission_accepted', 'alpha_id': aid})
            raise BrainError('HTTP 429：重试次数耗尽')
        client.submit.side_effect = submit
        with patch('scripts.research.research_campaign.refresh_pending'), patch('scripts.research.research_campaign.save'), patch('scripts.research.research_campaign.report'), patch('scripts.research.research_campaign.log'), patch('scripts.research.research_campaign.active_ids', return_value=set()), patch('scripts.research.research_campaign.eligible', return_value=True), patch('scripts.research.research_campaign.submission_cooldown_remaining', return_value=0), patch('scripts.research.research_campaign.throttle_submissions'):
            finalize(entry, {'new': entry}, client, 50)
        self.assertEqual(entry['stage'], 'submission_pending')
        self.assertTrue(entry['submission_started'])
        self.assertTrue(entry['submission_accepted'])

    def test_ambiguous_server_failure_reserves_submission_slot(self):
        entry = {'stage': 'simulated', 'candidate': {'slug': 'test'}, 'alpha': {'id': 'new', 'status': 'UNSUBMITTED'}}
        client = Mock()
        client.get_alpha.return_value = {'id': 'new', 'status': 'UNSUBMITTED'}
        client.submit.side_effect = BrainError('HTTP 500: {}')
        with patch('scripts.research.research_campaign.refresh_pending'), patch('scripts.research.research_campaign.save'), patch('scripts.research.research_campaign.report'), patch('scripts.research.research_campaign.log'), patch('scripts.research.research_campaign.active_ids', return_value=set()), patch('scripts.research.research_campaign.eligible', return_value=True), patch('scripts.research.research_campaign.submission_cooldown_remaining', return_value=0):
            finalize(entry, {'new': entry}, client, 50)
        self.assertEqual(entry['stage'], 'submission_pending')
        self.assertEqual(pending_ids({'new': entry}), {'new'})

    def test_missing_dates_do_not_shift_daily_alignment(self):
        schema = {'properties': [{'name': 'date'}, {'name': 'pnl'}]}
        a = dated_changes({'schema': schema, 'records': [['2020-01-01', 1], ['2020-01-03', 4]]})
        b = dated_changes({'schema': schema, 'records': [['2020-01-01', 1], ['2020-01-02', 2], ['2020-01-03', 4]]})
        self.assertEqual(set(a) & set(b), set())

    def test_sharpe_fitness_alone_not_enough(self):
        self.assertFalse(eligible({'is': {'sharpe': 3, 'fitness': 2, 'checks': []}}))

    def test_subuniverse_failure_prevents_submission(self):
        names = ['LOW_SHARPE', 'LOW_FITNESS', 'LOW_TURNOVER', 'HIGH_TURNOVER', 'CONCENTRATED_WEIGHT', 'LOW_SUB_UNIVERSE_SHARPE']
        a = {'is': {'sharpe': 2, 'fitness': 1.5, 'checks': [{'name': n, 'result': 'PASS'} for n in names]}}
        self.assertTrue(eligible(a))
        a['is']['checks'][-1]['result'] = 'FAIL'
        self.assertFalse(eligible(a))

    def test_submission_checks_survive_alpha_endpoint_omission(self):
        payload = {'is': {'checks': [{'name': 'SELF_CORRELATION', 'result': 'FAIL', 'value': .85, 'limit': .7}]}}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'data').mkdir()
            with patch('scripts.research.research_round.ROOT', root):
                render(('test', 'Test', 'Hybrid', 'rank(close)', 4, 'test'), DEFAULT_SETTINGS,
                       {'id': 'a', 'is': {'checks': []}}, '提交被平台拒绝：' + json.dumps(payload))
            content = (root/'data/已失败/test.md').read_text()
            self.assertIn('| SELF_CORRELATION | 0.85 |', content)
            self.assertIn('| FAIL |', content)


if __name__ == '__main__':
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from worldquant.correlation_filter import pearson, select, run
from scripts.catalog.organize_alphas import category
from scripts.research.research_round import render
from worldquant.brain_client import DEFAULT_SETTINGS


def alpha(aid, fitness=2):
    names = ['LOW_SHARPE', 'LOW_FITNESS', 'LOW_TURNOVER', 'HIGH_TURNOVER',
             'CONCENTRATED_WEIGHT', 'LOW_SUB_UNIVERSE_SHARPE']
    return {'id': aid, 'status': 'UNSUBMITTED', 'is': {
        'fitness': fitness, 'sharpe': 2, 'returns': .1, 'drawdown': .05,
        'turnover': .2, 'checks': [{'name': n, 'result': 'PASS'} for n in names]}}


class CorrelationTests(unittest.TestCase):
    def test_active_conflict_rejects_even_better_candidate(self):
        series = dict(enumerate(range(120)))
        result = select({'new': alpha('new', 9)}, {'old': {}}, {'new': series, 'old': series})
        self.assertEqual(result['new']['result'], 'FAIL')
        self.assertEqual(result['new']['conflicts'][0]['group'], 'ACTIVE')

    def test_best_fitness_wins_independent_of_input_order(self):
        series = dict(enumerate(range(120)))
        for ids in [('weak', 'best'), ('best', 'weak')]:
            result = select({k: alpha(k, 3 if k == 'best' else 2) for k in ids}, {},
                            {k: series for k in ids})
            self.assertEqual(result['best']['result'], 'PASS')
            self.assertEqual(result['weak']['conflicts'][0]['id'], 'best')

    def test_positive_threshold_does_not_reject_inverse_pnl(self):
        series = dict(enumerate(range(120)))
        result = select({'a': alpha('a')}, {'b': {}},
                        {'a': series, 'b': {k: -v for k, v in series.items()}})
        self.assertEqual(result['a']['result'], 'PASS')

    def test_insufficient_and_constant_series_raise(self):
        with self.assertRaises(ValueError):
            pearson({1: 2}, {1: 3})
        with self.assertRaises(ValueError):
            pearson(dict.fromkeys(range(100), 1), dict(enumerate(range(100))))

    def test_tie_uses_id_and_threshold_is_strict(self):
        series = dict(enumerate(range(120)))
        result = select({k: alpha(k) for k in ['b', 'a']}, {}, {k: series for k in ['b', 'a']})
        self.assertEqual(result['a']['result'], 'PASS')
        with patch('worldquant.correlation_filter.pearson', return_value={'correlation': .7, 'intervals': 120}):
            self.assertEqual(select({'a': alpha('a')}, {'b': {}}, {'a': {}, 'b': {}})['a']['result'], 'PASS')

    def test_integration_pagination_archival_and_render_persistence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'private/pnl').mkdir(parents=True)
            payload = {'schema': {'properties': [{'name': 'date'}, {'name': 'pnl'}]},
                       'records': [[f'{i:04}', i * i] for i in range(121)]}
            for aid in ['a', 'b', 'c']:
                (root / f'private/pnl/{aid}.json').write_text(json.dumps(payload))
            candidate = ('a', 'A', 'Hybrid', 'rank(close)', 4, 'test')
            with patch('scripts.research.research_round.ROOT', root):
                render(candidate, DEFAULT_SETTINGS, alpha('a'))
            state = {'a': {'stage': 'backtest_passed', 'alpha': alpha('a')}}
            client = Mock()
            client.get_alpha.return_value = alpha('a')
            pages = [{'count': 2, 'results': [{'id': 'b', 'status': 'ACTIVE'}]},
                     {'count': 2, 'results': [{'id': 'c', 'status': 'ACTIVE'}]}]
            with patch('worldquant.correlation_filter.fetch_json', side_effect=pages) as fetch:
                run(root, client, state)
            self.assertIn('offset=1', fetch.call_args_list[1].args[1])
            self.assertEqual(state['a']['stage'], 'rejected_correlation')
            self.assertTrue((root / 'data/已失败/a.md').exists())
            self.assertFalse((root / 'data/未提交/a.md').exists())
            with patch('scripts.research.research_round.ROOT', root):
                render(candidate, DEFAULT_SETTINGS, alpha('a'), '重新查询')
            self.assertTrue((root / 'data/已失败/a.md').exists())
            client.submit.assert_not_called()

    def test_failed_pnl_does_not_commit_decisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'private').mkdir()
            state = {'a': {'stage': 'backtest_passed', 'alpha': alpha('a')}}
            client = Mock()
            client.get_alpha.return_value = alpha('a')
            with patch('worldquant.correlation_filter.fetch_json', side_effect=[{'count': 0, 'results': []}, RuntimeError('unavailable')]):
                with self.assertRaises(RuntimeError):
                    run(root, client, state)
            self.assertFalse((root / 'private/correlation_filter.json').exists())
            self.assertEqual(state['a']['stage'], 'backtest_passed')

    def test_active_category_has_priority_over_local_failure(self):
        self.assertEqual(category('- Status: ACTIVE\n- Local correlation: {"result": "FAIL"}'), '已提交')


if __name__ == '__main__':
    unittest.main()

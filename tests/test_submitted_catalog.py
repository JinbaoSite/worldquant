import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.catalog.organize_alphas import publish_catalog


class SubmittedCatalogTest(unittest.TestCase):
    def test_exports_and_stale_details(self):
        def record(aid, status):
            return dict(local_id=aid, alpha_id=aid, name='Example', status=status,
                        platform_labels='ATOM', region='USA', universe='TOP3000', delay='1',
                        category='Model', sharpe='2', fitness='1.5', returns='0.1',
                        turnover='0.2', drawdown='0.05', self_corr='', updated='2026-12-20',
                        detail='research.html?id='+aid, expression='rank(close)',
                        settings='', hypothesis='')

        active = record('a1234567', '已提交')
        removed = record('b1234567', '已提交')
        others = [record(f'a900000{i}', status) for i, status in
                  enumerate(('已回测', '待提交', '待回测', '待优化', '已归档'))]
        origins = {'a1234567': {'BRAIN'}, 'b1234567': {'BRAIN'}}
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            assets = root/'assets'
            publish_catalog(root, [active, removed], origins)
            self.assertTrue((assets/'research/b.json').is_file())
            removed['status'] = '已回测'
            publish_catalog(root, [active, removed, *others, record('', '已提交')], origins)
            catalog = json.loads((assets/'catalog.json').read_text())
            self.assertEqual([r['alpha_id'] for r in catalog], ['a1234567'])
            with (assets/'submitted.csv').open(encoding='utf-8-sig') as f:
                self.assertEqual(list(csv.DictReader(f)), catalog)
            self.assertFalse((assets/'research/b.json').exists())
            self.assertEqual(list(json.loads((assets/'research/a.json').read_text())), ['a1234567'])
            index = (root/'alpha.md').read_text()
            self.assertIn('[a1234567]', index)
            for row in [removed, *others]:
                self.assertNotIn(row['alpha_id'], index)

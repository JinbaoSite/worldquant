import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.catalog.organize_alphas import CATALOG_COLUMNS, publish_catalog, submitted_summary
from scripts.catalog.submitted_details import extract, validate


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
            (root/'data').mkdir()
            details = {aid: dict(type='REGULAR', submitted='2026-12-20', description='按收盘价排名',
                                 code={'regular': 'rank(close)'}, settings=dict(region='USA',
                                 universe='TOP3000', delay=1, decay=0, neutralization='NONE',
                                 truncation=0.01), results=active) for aid in origins}
            (root/'data/submitted_details.json').write_text(json.dumps(details))
            summary = dict(Name='收盘价排名', ID=active['alpha_id'], Type='Regular',
                           Region='USA', Universe='TOP3000', Sharpe=2.1, Fitness=1.6,
                           Turnover=0.2, Returns=0.3, Tag='', Status='ACTIVE')
            summary.update({'Pyramid theme': 'USA/D1/PV', '收益率': 0.1})
            (root/'data/alphas.json').write_text(json.dumps(
                [summary, dict(summary, ID='c1234567', Status='UNSUBMITTED')]))
            publish_catalog(root, [active, removed], origins)
            self.assertTrue((assets/'research/b.json').is_file())
            removed['status'] = '已回测'
            publish_catalog(root, [active, removed, *others, record('', '已提交')], origins)
            catalog = json.loads((assets/'catalog.json').read_text())
            self.assertEqual([r['alpha_id'] for r in catalog], ['a1234567'])
            with (assets/'submitted.csv').open(encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                self.assertEqual(reader.fieldnames, [heading for heading, _, _ in CATALOG_COLUMNS])
                self.assertEqual(list(reader), [{k: str(v) for k, v in summary.items()}])
            self.assertEqual(catalog[0]['tag'], '')
            self.assertEqual(catalog[0]['name'], '收盘价排名')
            self.assertEqual(catalog[0]['pyramid_theme'], 'USA/D1/PV')
            self.assertFalse((assets/'research/b.json').exists())
            self.assertEqual(list(json.loads((assets/'research/a.json').read_text())), ['a1234567'])
            index = (root/'alpha.md').read_text()
            self.assertIn('[a1234567]', index)
            self.assertIn('10.00% | 20.00% | 30.00%', index)
            self.assertNotIn('c1234567', index)
            self.assertEqual(json.loads((root/'data/submitted_summary.json').read_text()), [summary])
            (root/'data/alphas.json').unlink()
            publish_catalog(root, [active], origins)
            self.assertEqual(json.loads((assets/'catalog.json').read_text()), catalog)
            for row in [removed, *others]:
                self.assertNotIn(row['alpha_id'], index)

    def test_all_submitted_details(self):
        root = Path(__file__).resolve().parents[1]
        rows = json.loads((root/'assets/catalog.json').read_text())
        shards = {k: v for p in (root/'assets/research').glob('*.json')
                  for k, v in json.loads(p.read_text()).items()}
        self.assertEqual({row['alpha_id'] for row in rows}, set(shards))
        source = (root/'data/submitted_details.json').read_text().splitlines()
        snapshot = submitted_summary(root)
        for row in rows:
            aid = row['alpha_id']
            detail = shards[aid]
            validate(aid, detail)
            self.assertTrue(detail['tags'])
            self.assertTrue(source[detail['sourceLine']-1].startswith(f'"{aid}":'))
            self.assertEqual(row['status'], '已提交')
            self.assertEqual(row['detail'], f'research.html?id={aid}')
            if aid in snapshot:
                for heading, _, key in CATALOG_COLUMNS:
                    if key != 'status':
                        self.assertEqual(row[key], snapshot[aid][heading])
            for key in ('returns', 'drawdown', 'turnover', 'fitness', 'sharpe'):
                self.assertEqual(float(row[key]), detail['results'][key])
            for key in ('region', 'universe', 'delay'):
                self.assertEqual(str(row[key]), str(detail['settings'][key]))

    def test_incomplete_super_is_rejected(self):
        with self.assertRaises(ValueError):
            validate('a1234567', dict(type='SUPER', submitted='2026-12-20', description='选取成分',
                                      code={'selection': '1'}, settings={}, results={}))
        with self.assertRaises(ValueError):
            extract({'id': 'a1234567', 'status': 'UNSUBMITTED'}, '仅回测')

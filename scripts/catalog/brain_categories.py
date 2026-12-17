"""Derive BRAIN data categories from dataset IDs and field catalog evidence."""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

from scripts.catalog.research_inventory import RUN_PATTERNS, read_rows

UNKNOWN = '未核验'
TOKEN = re.compile(r'\b[A-Za-z_][A-Za-z_0-9]*\b(?!\s*\()')


def metadata(node):
    if isinstance(node, dict):
        if isinstance(node.get('category'), dict) and node.get('id'):
            yield node
        else:
            for value in node.values():
                yield from metadata(value)
    elif isinstance(node, list):
        for value in node:
            yield from metadata(value)


def dataset_categories(root):
    return {r['dataset_id']:r['category'] for r in read_rows(root/'data/catalogs/USA_TOP3000_DATASETS_20261201.csv')}


def field_categories(private):
    fields = defaultdict(set)
    for path in sorted(private.rglob('*.json')):
        if not (path.parent.name=='catalog' or path.name.startswith(('all_', 'fields_', 'field_snapshot'))
                or path.name in ('catalog.json','fields.json','catalog_partial.json')):
            continue
        for item in metadata(json.loads(path.read_text())):
            region=item.get('region')
            if region and isinstance(item.get('dataset'), dict) and item['category'].get('name'):
                fields[(region,item['id'])].add(item['category']['name'])
    return fields


def refresh(root):
    private=root/'private'
    if not private.is_dir():
        raise SystemExit('更新字段匹配快照需要本地 BRAIN 数据字段目录和回测记录。')
    fields=field_categories(private)
    if not fields:
        raise SystemExit('未找到可核验的数据字段目录。')
    records={}
    def collect(key,region,expression):
        if key in records or not expression:
            return
        categories=set()
        for token in TOKEN.findall(expression):
            names=fields.get((region,token),set())
            if len(names)==1:
                categories.update(names)
        if categories:
            records[key]=' / '.join(sorted(categories))
    for r in read_rows(root/'data/alpha_registry.csv'):
        collect(r['alpha_id'] or r['local_id'],r['region'],r['expression'])
    for pattern in RUN_PATTERNS:
        for p in private.glob(pattern):
            payload=json.loads(p.read_text())
            items=payload.values() if p.name=='ACTIVE.json' else [payload.get('alpha',payload)]
            for a in items:
                if isinstance(a,dict) and a.get('id'):
                    collect(a['id'],(a.get('settings') or {}).get('region'),(a.get('regular') or {}).get('code'))
    with (root/'data/brain_field_categories.csv').open('w',encoding='utf-8',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['record_id','categories'])
        writer.writerows(sorted(records.items()))


def apply_categories(root,rows):
    # Single-dataset classification and its documented dataset ID take precedence.
    datasets=dataset_categories(root)
    names={r['record_id']:r['categories'] for r in read_rows(root/'data/brain_field_categories.csv')}
    for p in sorted((root/'reports/markets').rglob('*_ATOM_TRIALS_*.csv')):
        for r in read_rows(p):
            if r['atom']=='True' and r['dataset'] in datasets:
                names[r['id']]=datasets[r['dataset']]
    for r in rows:
        r['category']=names.get(r['alpha_id'] or r['local_id'],UNKNOWN)


if __name__=='__main__':
    refresh(Path(__file__).resolve().parents[2])

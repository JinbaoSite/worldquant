"""Classify Alpha cards without API writes and build alpha.md."""
from pathlib import Path
import re
from collections import Counter
import json
from scripts.catalog.brain_categories import apply_categories
from scripts.catalog.research_inventory import ID, merge_research
from scripts.catalog.submitted_details import validate
import os
import csv
import hashlib
from io import StringIO

ROOT = Path(__file__).resolve().parents[2]
GROUPS = ('已提交', '未提交', '已失败', '待回测')
CATALOG_COLUMNS = (
    ('Name', '名称', 'name'), ('ID', 'ID', 'alpha_id'), ('Type', '类型', 'type'),
    ('Pyramid theme', '金字塔主题', 'pyramid_theme'), ('Region', '市场', 'region'),
    ('Universe', '股票池', 'universe'), ('Sharpe', 'Sharpe', 'sharpe'),
    ('Fitness', 'Fitness', 'fitness'), ('收益率', '收益率', 'returns'),
    ('Turnover', '换手率', 'turnover'), ('Returns', '回撤', 'drawdown'),
    ('Tag', '平台标识', 'tag'), ('Status', '状态', 'status'),
)
PERCENT_FIELDS = ('returns', 'turnover', 'drawdown')


def field(text, name):
    m = re.search(r'^- ' + re.escape(name) + r': (.*)$', text, re.M)
    return m.group(1).strip() if m else ''


def category(text):
    if field(text, 'Status') == 'ACTIVE':
        return '已提交'
    note = field(text, 'Submission')
    if note.startswith('回测失败：') or '与 ACTIVE 的日 PnL 绝对相关超过' in note:
        return '已失败'
    local = field(text, 'Local correlation')
    if local and json.loads(local).get('result') == 'FAIL':
        return '已失败'
    if re.search(r'\|\s*(?:FAIL|ERROR)\s*\|', text) or field(text, 'Submission').startswith('提交被平台拒绝：'):
        return '已失败'
    note = field(text, 'Submission')
    if any(word in note for word in ('尚未确认', '待确认', '超时', '结果未知')):
        return '待回测'
    checks = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if line.startswith('|') and len(cells) == 4:
            checks[cells[0]] = cells[-1]
    required = {'Sharpe', 'Fitness', 'LOW_TURNOVER', 'HIGH_TURNOVER',
                'CONCENTRATED_WEIGHT', 'LOW_SUB_UNIVERSE_SHARPE'}
    if (field(text, 'Status') == 'UNSUBMITTED'
            and all(checks.get(name) == 'PASS' for name in required)
            and all(result != 'PENDING' or name == 'SELF_CORRELATION'
                    for name, result in checks.items())):
        return '未提交'
    return '待回测'


def card_path(root, slug):
    for group in GROUPS:
        p = root / 'data' / group / f'{slug}.md'
        if p.exists():
            return p
    return root / 'data' / f'{slug}.md'


def write_card(root, slug, text):
    old = card_path(root, slug)
    new = root / 'data' / category(text) / f'{slug}.md'
    new.parent.mkdir(parents=True, exist_ok=True)
    new.write_text(text, encoding='utf-8')
    if old != new and old.exists():
        old.unlink()


def cell(value):
    return value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('|', '&#124;').replace('\n', '<br>')


def main():
    data = ROOT / 'data'
    cards = list(data.rglob('*.md'))
    moves = {}
    for group in GROUPS:
        (data / group).mkdir(exist_ok=True)
    # Validate every target before moving any file; never overwrite another card.
    plan = []
    targets = set()
    for old in cards:
        text = old.read_text()
        new = data / category(text) / old.name
        if new in targets or (new != old and new.exists()):
            raise RuntimeError(f'Duplicate destination: {new}')
        targets.add(new); plan.append((old, new))
    for old, new in plan:
        if old != new:
            moves[old.relative_to(ROOT).as_posix()] = new.relative_to(ROOT).as_posix()
            old.rename(new)
    # Preserve links in existing project summaries.
    for doc in [*ROOT.glob('*.md'), *(ROOT/'reports').rglob('*.md')] if moves else []:
        if doc.name == 'alpha.md':
            continue
        text = doc.read_text()
        original = text
        for old, new in moves.items():
            old_ref = os.path.relpath(ROOT / old, doc.parent)
            new_ref = os.path.relpath(ROOT / new, doc.parent)
            text = text.replace('](' + old_ref + ')', '](' + new_ref + ')')
        if text != original:
            doc.write_text(text)
    build_index(data)


def record(path):
    text = path.read_text()
    props = dict(re.findall(r'^- ([^:\n]+): (.*)$', text, re.M))
    settings = {}
    results = {}
    reasons = []
    for line in text.splitlines():
        if not line.startswith('|'):
            continue
        cells = [item.strip() for item in line.strip('|').split('|')]
        if len(cells) == 2 and cells[0] not in ('参数', '---'):
            settings[cells[0]] = cells[1]
        if len(cells) == 4:
            key, value, _, verdict = cells
            results[key] = value
            if verdict in ('FAIL', 'ERROR'):
                reasons.append(key)
    note = props.get('Submission', '')
    if (json.loads(props.get('Local correlation') or '{}').get('result') == 'FAIL'
            or '与 ACTIVE 的日 PnL 绝对相关超过' in note):
        reasons.append('LOCAL_CORRELATION')
    if note.startswith('回测失败：'):
        reasons.append('SIMULATION_ERROR')
    group = path.parent.name
    if group == '已失败':
        group = '待优化' if reasons and set(reasons) <= {
            'SELF_CORRELATION', 'PROD_CORRELATION', 'LOCAL_CORRELATION'
        } and all(re.search(r'^\| '+key+r' \|[^\n]+\| PASS \|', text, re.M)
                  for key in ('Sharpe', 'Fitness')) else '已归档'
        if not reasons:
            reasons.append('其他明确失败')
    elif group == '未提交':
        group = '待提交'
    match = re.search(r'## Alpha\s*```[^\n]*\n(.*?)\n```', text, re.S)
    expr = match.group(1).strip() if match else ''
    region, _, universe = settings.get('Region / Universe', '').partition(' / ')
    aid = props.get('Aplah ID', '')
    return dict(local_id=path.stem, alpha_id='' if aid == '尚未生成' else aid,
                name=props.get('Name') or path.stem, category=props.get('Category', ''),
                region=region, universe=universe, delay=settings.get('Delay',''),
                sharpe=results.get('Sharpe',''), fitness=results.get('Fitness',''),
                returns=results.get('Returns',''), turnover=results.get('Turnover',''),
                drawdown=results.get('Drawdown',''), self_corr=results.get('SELF_CORRELATION',''),
                status=group, updated=props.get('Updated',''), fail_reason=', '.join(reasons),
                expression=expr, expression_hash=hashlib.sha256(expr.encode()).hexdigest() if expr else '',
                settings=json.dumps(settings,ensure_ascii=False,sort_keys=True),
                hypothesis=props.get('Research hypothesis',''), detail=path.relative_to(ROOT).as_posix())


def write_csv(path, rows, keys):
    stream = StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=keys)
    writer.writeheader()
    writer.writerows(rows)
    path.write_bytes(stream.getvalue().encode('utf-8-sig'))


def classification_labels(record_ids, data):
    # Keep a portable extract so the index can also be rebuilt from a Git checkout.
    evidence = data / 'alpha_classifications.csv'
    columns = ['alpha_id', 'classification_ids', 'snapshot_date']
    known = {}
    if evidence.exists():
        with evidence.open(encoding='utf-8-sig') as stream:
            known = {r['alpha_id']: r for r in csv.DictReader(stream)}
    ids_to_labels = {'DATA_USAGE:SINGLE_DATA_SET': 'ATOM',
                     'POWER_POOL:POWER_POOL_ELIGIBLE': 'Power Pool'}
    for path in sorted((ROOT / 'private').glob('*_[0-9]*/[A-Z]*.json')):
        date = path.parent.name.rsplit('_', 1)[-1]
        if path.name not in ('ACTIVE.json', 'UNSUBMITTED.json') or not re.fullmatch(r'\d{8}', date):
            continue
        payload = json.loads(path.read_text())
        for alpha in payload.values() if isinstance(payload, dict) else payload:
            aid = alpha.get('id')
            classes = alpha.get('classifications')
            if aid not in record_ids or not isinstance(classes, list):
                continue
            if date < known.get(aid, {}).get('snapshot_date', ''):
                continue
            codes = {c['id'] for c in classes}
            known[aid] = dict(alpha_id=aid, classification_ids=','.join(
                code for code in ids_to_labels if code in codes), snapshot_date=date)
    write_csv(evidence, [known[k] for k in sorted(known)], columns)
    return {aid: '、'.join(ids_to_labels[c] for c in row['classification_ids'].split(',') if c)
            or '无此两类标识' for aid, row in known.items()}


def build_index(data):
    rows = [record(p) for group in GROUPS for p in sorted((data/group).glob('*.md'))]
    labels = classification_labels({r['alpha_id'] for r in rows if r['alpha_id']}, data)
    for row in rows:
        row['platform_labels'] = labels.get(row['alpha_id'], '未核验')
    origins = merge_research(ROOT, rows)
    apply_categories(ROOT, rows)
    rows.sort(key=lambda r: (r['updated'], r['local_id']), reverse=True)
    keys = list(rows[0]) if rows else ['local_id','alpha_id','status','detail']
    write_csv(data/'alpha_registry.csv', rows, keys)
    failed = [r for r in rows if r['status'] in ('待优化','已归档')]
    archive = data/'已归档'
    archive.mkdir(exist_ok=True)
    write_csv(archive/'failed_alphas.csv', failed, keys)
    counts = Counter(r['status'] for r in rows)
    stats = Counter(reason for r in failed for reason in r['fail_reason'].split(', '))
    report = ROOT/'reports'/'failed_stats.md'
    report.parent.mkdir(exist_ok=True)
    report.write_text('\n'.join(['# Alpha 失败原因统计', '',
        f'共 {len(failed)} 条失败记录，其中 {counts["待优化"]} 条列入待优化。一条记录可以有多项失败原因。',
        '', '| 检查项 | 记录数 |', '| --- | ---: |',
        *(f'| {k} | {v} |' for k,v in stats.most_common()), '']))
    publish_catalog(ROOT, rows, origins)
    print(dict(counts))


def publish_catalog(root, records, origins):
    """Use one submitted-only selection for every GitHub Pages export."""
    rows = [r for r in records if r['status'] == '已提交' and ID.fullmatch(r['alpha_id'])]
    details = json.loads((root/'data/submitted_details.json').read_text())
    source_lines = {aid: n for n, aid in enumerate(details, start=2)}
    shards = {}
    catalog = []
    web_fields = ('local_id', 'alpha_id', 'name', 'status', 'platform_labels', 'region',
                  'universe', 'delay', 'category', 'sharpe', 'fitness', 'returns',
                  'turnover', 'drawdown', 'self_corr', 'updated', 'detail')
    for row in rows:
        aid = row['alpha_id']
        detail = details.get(aid, {})
        validate(aid, detail)
        settings = detail['settings']
        tags = ['Super Alpha' if detail['type'] == 'SUPER' else 'Regular Alpha',
                settings['region'], settings['universe'], f"Delay {settings['delay']}"]
        tags += [t for t in row['category'].split(' / ') if t and t != '未核验']
        tags += [t for t in row['platform_labels'].split('、') if t in ('ATOM', 'Power Pool')]
        sources = sorted(origins.get(aid, []))
        if row['detail'].endswith('.md'):
            sources.insert(0, row['detail'])
            tags += field((root/row['detail']).read_text(), 'Tags').split(', ')
        labels = {'Single Data Set Alpha': 'ATOM', 'Power Pool Alpha': 'Power Pool'}
        tags.extend(labels.get(t, t) for t in detail.pop('labels', []))
        unique = {}
        for tag in tags:
            if tag:
                unique.setdefault(tag.replace(' ', '').lower(), tag)
        detail['tags'] = list(unique.values())
        detail['sourceLine'] = source_lines[aid]
        detail['sources'] = sources
        if row.get('hypothesis'):
            detail['hypothesis'] = row['hypothesis']
        shards.setdefault(aid[0].lower(), {})[aid] = detail
        entry = {key: row[key] for key in web_fields}
        entry['detail'] = f'research.html?id={aid}'
        entry['type'] = detail['type'].title()
        if detail['type'] == 'SUPER':
            entry['name'] = f"{settings['region']} · Super Alpha"
        catalog.append(entry)
    write_catalog_summary(root, catalog)
    assets = root / 'assets'
    target = assets/'research'
    target.mkdir(exist_ok=True)
    for key, entries in shards.items():
        (target/f'{key}.json').write_text(json.dumps(entries, ensure_ascii=False, separators=(',', ':')))
    # A shard can disappear when the final record for its initial is removed.
    for path in target.glob('[a-z0-9].json'):
        if path.stem not in shards:
            path.unlink()


def submitted_summary(root):
    """Use the public extract on clean checkouts, plus any newer local ACTIVE rows."""
    snapshot = {}
    for filename in ('submitted_summary.json', 'alphas.json'):
        path = root/'data'/filename
        if path.exists():
            for row in json.loads(path.read_text(encoding='utf-8')):
                if row['Status'] == 'ACTIVE':
                    snapshot[row['ID']] = row
    return snapshot


def write_catalog_summary(root, catalog):
    """Enrich the submitted catalog with the BRAIN summary and write all list formats."""
    snapshot = submitted_summary(root)
    catalog = [dict(row) for row in catalog]
    for row in catalog:
        row['pyramid_theme'] = ''
        label = row['platform_labels']
        row['tag'] = label if label in ('ATOM', 'Power Pool') else ''
        if source := snapshot.get(row['alpha_id']):
            for heading, _, key in CATALOG_COLUMNS:
                if key not in ('alpha_id', 'status'):
                    row[key] = source[heading]

    assets = root/'assets'
    assets.mkdir(exist_ok=True)
    (assets/'catalog.json').write_text(json.dumps(catalog, ensure_ascii=False,
                                                  separators=(',', ':')), encoding='utf-8')
    csv_rows = [{heading: 'ACTIVE' if key == 'status' else row[key]
                 for heading, _, key in CATALOG_COLUMNS} for row in catalog]
    write_csv(assets/'submitted.csv', csv_rows, [heading for heading, _, _ in CATALOG_COLUMNS])
    if (root/'data/alphas.json').exists():
        public = [row for row in csv_rows if row['ID'] in snapshot]
        lines = [json.dumps(row, ensure_ascii=False, allow_nan=False) for row in public]
        (root/'data/submitted_summary.json').write_text('[\n' + ',\n'.join(lines) + '\n]\n',
                                                       encoding='utf-8')

    lines = ['# Alpha 因子库', '', f'已成功提交 {len(catalog)} 个 Alpha · [下载已提交清单](assets/submitted.csv)', '',
             '点击编号查看因子详情。空缺用 — 表示。', '',
             '金字塔主题取 BRAIN 返回的首项。平台标识同时为 ATOM 和 Power Pool 时留空。', '']
    columns = [(label, key) for _, label, key in CATALOG_COLUMNS]
    lines += ['| '+' | '.join(k for k,_ in columns)+' |','| '+' | '.join('---' for _ in columns)+' |']
    for r in catalog:
        values = []
        for _,key in columns:
            value = r[key]
            if key == 'alpha_id':
                href = r['detail']
                if href.startswith('research.html?'):
                    href = 'https://dongjinbao.com/worldquant/' + href
                value = f"[{cell(value)}]({href})"
            elif key == 'status':
                value = 'ACTIVE'
            elif value in (None, ''):
                value = '' if key in ('pyramid_theme', 'tag') else '—'
            elif key in PERCENT_FIELDS:
                value = f'{float(value):.2%}'
            else:
                value = cell(str(value))
            values.append(value)
        lines.append('| '+' | '.join(values)+' |')
    (root/'alpha.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()

"""Resolve research report locations and preserve project-relative Markdown links."""
import os
import re
from pathlib import Path
from urllib.parse import urlsplit
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {
    'consultant': ('顾问日报与收入复盘', ('CONSULTANT_', 'OSMOSIS_')),
    'backtests': ('回测与研究总结', ('FIFTY_BACKTEST_', 'ONE_BACKTEST_', 'BACKTEST_RESULTS', 'RESEARCH_COMPLETION_')),
    'selection': ('组合筛选与相关性核验', ('FIFTY_DIVERSE_', 'FIFTY_LOWCORR_')),
    'markets': ('区域与主题专项', ('ASI_', 'CHN_', 'USA_', 'CAC_')),
    'super': ('Super Alpha', ('SUPER_ALPHA_',)),
    'submissions': ('提交记录与结果', ('ALPHA_RESULTS', 'FIVE_SUBMISSION_', 'TEN_SUBMISSION_', 'NEW_TEN_', 'RANKED_', 'REMAINING90_', 'TOP10_')),
}


def report_path(path, root=ROOT):
    if path.parent == root and path.suffix in {'.md', '.csv', '.json', '.tmp'}:
        for folder, (_, prefixes) in SECTIONS.items():
            if path.name.startswith(prefixes):
                if path.name.startswith('USA_TOP3000_DATASETS_'):
                    return root/'data'/'catalogs'/path.name
                date = re.search(r'20\d{2}-?\d{2}-?\d{2}', path.name)
                batch = date[0].replace('-', '') if date else 'summary'
                return root/'reports'/folder/batch/path.name
    return path


def output_path(path):
    dest = report_path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    return dest


def rebase_links(content, before, after, root=ROOT):
    def replace(match):
        ref = urlsplit(match[1])
        if ref.scheme or ref.netloc or not ref.path or ref.path.startswith('/'):
            return match[0]
        target = report_path(Path(os.path.normpath(before / ref.path)), root)
        relative = os.path.relpath(target, after)
        return '](' + ref._replace(path=relative).geturl() + ')'
    return re.sub(r'\]\(([^()\s]+)\)', replace, content)


def write_report(path, content, *, append=False, root=ROOT):
    dest = report_path(path, root)
    dest.parent.mkdir(parents=True, exist_ok=True)
    content = rebase_links(content, path.parent, dest.parent, root)
    if append:
        with dest.open('a', encoding='utf-8') as stream:
            stream.write(content)
    else:
        with NamedTemporaryFile('w', encoding='utf-8', dir=dest.parent, delete=False) as stream:
            stream.write(content)
        Path(stream.name).replace(dest)
    return dest

def rebuild_report_index(root=ROOT):
    lines = ['# 研究报告目录', '',
             '[项目说明](../README.md) · [Alpha 因子库](../alpha.md) · [失败原因统计](failed_stats.md)', '']
    for folder, (title, _) in SECTIONS.items():
        area = root/'reports'/folder
        files = sorted(path for path in area.rglob('*') if path.suffix in {'.md', '.csv', '.json'})
        batches = sorted({path.parent for path in files}, reverse=True)
        lines.extend([f'## {title}', ''])
        for batch in batches:
            links = []
            for path in sorted((p for p in files if p.parent == batch),
                               key=lambda p: (p.suffix != '.md', p.name)):
                href = path.relative_to(root/'reports').as_posix()
                links.append(f'[{path.name}]({href})')
            lines.append(f"- **{batch.name}** · " + ' · '.join(links))
        lines.append('')
    (root/'reports/README.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    rebuild_report_index()

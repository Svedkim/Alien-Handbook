"""Check the 28 December 2026 cross-case data and interactive map offline."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / 'data' / (name + '.csv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def keyed(name, field):
    rows = read(name)
    index = {r[field]: r for r in rows}
    assert len(rows) == len(index), name
    return index


def check_book_links():
    """The four keys locate different passages in a single catalogue entry."""
    entries = keyed('sources', 'key') | keyed('forum_sources', 'key')
    book = {k: entries[k] for k in ('04', 'I20', 'F02', 'F23')}
    assert len({r['url'] for r in book.values()}) == 1
    assert all('Skinwalkers at the Pentagon (2021)' in r['source'] for r in book.values())
    for filename, keys in [('README.md', ['04']), ('PROJECT_FORUM.md', ['I20', 'F02', 'F23'])]:
        text = (HERE / filename).read_text(encoding='utf-8')
        for k in keys:
            prefix = f'[{k}]('
            assert text.count(prefix) == text.count(prefix + book[k]['url'] + ')') > 0


def check_map():
    html = (HERE / 'UFO_Information_Network.html').read_text(encoding='utf-8')
    payload = html.split('const [rows,sources,core,extra,totals,hits]=')[1].splitlines()[0]
    rows, sources, core, extra, totals, hits = json.loads(payload.rstrip(';'))
    refs = keyed('sources', 'key')
    assert len(refs) == 103
    assert sources == {k: [v['source'], v['url']] for k, v in refs.items()}
    assert all(v['url'].startswith('https://') for v in refs.values())
    assert len(core) == 12 and len(extra) == 9 and not set(core).intersection(extra)
    routes = read('routes')
    assert len(routes) == len(rows) == 120
    groups = [Counter(), Counter(), Counter()]
    nodes, links = set(), []
    for i, r in enumerate(routes, 1):
        assert r['id'] == f'R{i:03}'
        assert list(r.values())[1:] == rows[i - 1]
        assert set(r['sources'].split()) <= refs.keys()
        p = r['path'].split('>')
        assert len(p) >= 3 and len(p) % 2 and all(p)
        ends = set(p[::2])
        nodes.update(ends)
        for counter, banned in zip(groups, [[], core, core + extra]):
            if ends.isdisjoint(banned):
                counter[r['topic']] += 1
        for j in range(0, len(p) - 1, 2):
            links.append([p[j], p[j+2], p[j+1], r['date'], r['id'], r['sources']])
    assert len(nodes) == 114 and len(links) == 154
    assert links == [list(r.values()) for r in read('links')]
    counts = [[k] + [g[k] for g in groups] for k in groups[0]]
    counts.append(['All'] + [sum(g.values()) for g in groups])
    assert counts == totals and counts[-1] == ['All', 120, 83, 57]
    print('Full / core removed / wider group removed', counts)

    panel = keyed('case_panels', 'case_id')
    assert list(panel) == [f'UAP-{i:04}' for i in (*range(7, 13), *range(24, 30))]
    assert all(set(r['sources'].split()) <= refs.keys() for r in panel.values())
    assert {k for k, r in panel.items() if r['route'] in ('TTSA', 'Joint')} == set(list(panel)[:5])
    assert {k for k, r in panel.items() if r['surviving_record'] == 'Yes'} == (
        set(list(panel)[:4]) | {'UAP-0012'})
    catalogue = read('catalogues')
    assert all(r['source'] in refs for r in catalogue)
    total = sum(int(r['entries']) for r in catalogue)
    assert total == 237331 and round(100 * int(catalogue[0]['entries']) / total, 2) == 85.87

    statements = keyed('hearing_check', 'statement')
    direct = ['Skinwalker', 'Bigelow', 'Knapp']
    expanded = direct + ['NIDS', 'BAASS', 'AAWSAP']
    assert len(statements) == len(hits) == 12
    for i, (k, r) in enumerate(statements.items()):
        assert k == f'H{i + 1:02}' and sources[k][0] == r['author']
        assert {t: int(v) for t, v in list(r.items())[2:]} == hits[i]
    for terms, expected in [(direct, {'H09', 'H10'}), (expanded, {'H06', 'H07', 'H09', 'H10'})]:
        assert {k for k, r in statements.items() if any(int(r[t]) for t in terms)} == expected
    labels = keyed('aaro_labels', 'label')
    claimants, paranormal, sample, remit = [
        {k for k, r in labels.items() if r[column] == '1'}
        for column in ('repeated_claims', 'paranormal_work', 'crash_sample', 'expanded_remit')
    ]
    assert list(map(len, [claimants, paranormal, sample, remit])) == [11, 5, 4, 6]
    assert len(claimants & (paranormal | sample | remit)) == 10
    print('Case panels, catalogues, hearing counts and AARO memberships agree.')


def check_forum():
    refs = keyed('forum_sources', 'key')
    assert set(refs) == {f'{prefix}{i:02}' for prefix, n in [('I', 27), ('F', 28)]
                         for i in range(1, n+1)}
    assert all(v['url'].startswith('https://') for v in refs.values())
    reports = keyed('monthly_reports', 'month')
    assert list(reports) == [f'{2009+i//12}-{i%12+1:02}' for i in range(9, 21)]
    assert [m for m, r in reports.items() if r['located_release']] == ['2009-11']
    pages = [int(r['listed_pages']) for r in reports.values()]
    assert sum(pages) == 1398 and sum(pages) - pages[1] == 1243
    assert sum(pages[3:]) == 906 and sum(pages[6:]) == 656
    assert sum(pages[7:]) == 404 and sum(pages[9:]) == 229
    lines = keyed('option_year', 'line')
    assert sorted(lines) == [str(i) for i in range(1001, 1008)]
    plan = [int(r['conditional_usd'] or 0) for r in lines.values()]
    actual = [int(r['obligated_usd']) for r in lines.values()]
    assert sum(plan) == 25000000 and sum(actual) == 11948810
    share = sum(actual) / sum(plan)
    # Compare travel as a single category since February split it over two lines.
    actual[4] += actual.pop()
    assert plan.pop() == 0 and actual[4] == 55000
    deviations = [b - a * share for a, b in zip(plan, actual)]
    assert max(map(abs, deviations)) < 42
    print(f'404 listed pages. Funded share {share:.5%}. Largest deviation ${max(map(abs, deviations)):.2f}.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without Python optimisation so assertions are active.')
    check_book_links()
    check_map()
    check_forum()

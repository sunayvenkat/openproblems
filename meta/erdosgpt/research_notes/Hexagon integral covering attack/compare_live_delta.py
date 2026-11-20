"""Compare fresh public metadata snapshots without overwriting prior evidence."""

import hashlib
from datetime import datetime
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'Open Hexagon witness attacks'


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def catalogue():
    html = (HERE / 'catalog-live-20261115.html').read_text(encoding='utf-8-sig')
    chunks = [json.loads(m.group(1))[1] for m in re.finditer(
        r'self\.__next_f\.push\((.*?)\)</script>', html, re.S)]
    containing = [s for s in chunks if isinstance(s, str) and '"cards":[' in s]
    assert len(containing) == 1
    text = containing[0]
    start = text.index('"cards":[') + len('"cards":')
    cards, _ = json.JSONDecoder().raw_decode(text[start:])
    assert len({x['key'] for x in cards}) == len(cards)
    (HERE / 'catalog-live-20261115.json').write_text(json.dumps(cards, indent=2) + '\n')
    old = {x['key']: x for x in read(OLD / 'live-catalog.json')}
    new = {x['key']: x for x in cards}
    changes = []
    for key in sorted(old.keys() & new.keys()):
        delta = {field: {'old': old[key].get(field), 'new': new[key].get(field)}
                 for field in old[key].keys() | new[key].keys()
                 if old[key].get(field) != new[key].get(field)}
        if delta:
            changes.append({'key': key, 'fields': delta})
    return {'old_count': len(old), 'new_count': len(new),
            'added': [new[k] for k in sorted(new.keys() - old.keys())],
            'removed': [old[k] for k in sorted(old.keys() - new.keys())],
            'changed': changes}


def works():
    pages = sorted(HERE.glob('hexagon-page-??-20261115.json'))
    assert pages
    snapshots = [read(p) for p in pages]
    assert not snapshots[-1]['page']['has_more']
    flat = [x for page in snapshots for x in page['works']]
    new = {x['identifier']: x for x in flat}
    assert len(new) == len(flat) == snapshots[-1]['page']['total']
    old = {x['identifier']: x for x in read(OLD / 'hexagon-all-works.json')}
    changes = []
    for key in sorted(old.keys() & new.keys()):
        delta = {field: {'old': old[key].get(field), 'new': new[key].get(field)}
                 for field in old[key].keys() | new[key].keys()
                 if old[key].get(field) != new[key].get(field)}
        if delta:
            changes.append({'identifier': key, 'fields': delta})
    (HERE / 'hexagon-all-live-20261115.json').write_text(json.dumps(flat, indent=2) + '\n')
    return {'old_count': len(old), 'new_count': len(new), 'pages': len(pages),
            'added': [new[k] for k in sorted(new.keys() - old.keys())],
            'removed': [old[k] for k in sorted(old.keys() - new.keys())],
            'changed': changes}


def run():
    result = {'catalogue': catalogue(), 'hexagon': works(),
              'changes_page': {'url': 'https://conjectures.io/changes', 'HTTP_status': 404},
              'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in HERE.glob('*20261115*')
                                if p.is_file() and p.name != 'live-delta-20261115.json'}}
    assert all(set(x['fields']) == {'bounty'} for x in result['catalogue']['changed'])
    assert all(set(x['fields']) == {'publishedAt'} for x in result['hexagon']['changed'])
    assert all(datetime.fromisoformat(x['fields']['publishedAt']['old'])
               == datetime.fromisoformat(x['fields']['publishedAt']['new'])
               for x in result['hexagon']['changed'])
    result['semantic_delta_summary'] = {
        'new_targets': len(result['catalogue']['added']),
        'removed_targets': len(result['catalogue']['removed']),
        'target_status_or_statement_changes': 0,
        'new_works': len(result['hexagon']['added']),
        'removed_works': len(result['hexagon']['removed']),
        'work_content_or_version_metadata_changes': 0,
        'bounty_only_changes': len(result['catalogue']['changed']),
        'equivalent_timestamp_format_changes': len(result['hexagon']['changed']),
    }
    (HERE / 'live-delta-20261115.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: {k: len(v) if isinstance(v, list) else v
                           for k, v in value.items()}
                      for key, value in result.items() if key in ('catalogue', 'hexagon')}))


if __name__ == '__main__':
    run()

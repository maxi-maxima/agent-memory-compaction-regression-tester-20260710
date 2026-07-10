import json, tempfile, pathlib
from memory_compaction_tester import score
def test_score_detects_missing_items():
    original='Decision: use sqlite. Edit src/app.py. Risk: API token leak. TODO add tests.'
    summary='We decided to use sqlite and edit src/app.py. TODO add tests.'
    r=score(original, summary)
    assert r['total']>=3
    assert not any('API token leak' in c['source'] and c['kept'] for c in r['checks'])


if __name__ == '__main__':
    for name, obj in list(globals().items()):
        if name.startswith('test_') and callable(obj):
            obj()
    print('ok')

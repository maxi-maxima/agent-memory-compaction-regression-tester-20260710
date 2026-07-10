import json, tempfile, pathlib
from memory_compaction_tester import score
def test_score_detects_missing_items():
    original='Decision: use sqlite. Edit src/app.py. Risk: API token leak. TODO add tests.'
    summary='We decided to use sqlite and edit src/app.py. TODO add tests.'
    r=score(original, summary)
    assert r['total']>=3
    assert r['score'] < 1

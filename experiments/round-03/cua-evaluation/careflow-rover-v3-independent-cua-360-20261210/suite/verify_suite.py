"""Offline suite integrity checks only; does not access the application."""
from pathlib import Path
import json,hashlib,csv,collections,sys
root=Path(__file__).resolve().parent
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((root/'suite_manifest.json').read_text(encoding='utf-8'))
for name,expected in m['files_sha256'].items():
    p=root/name
    check(p.exists(),f'Missing: {name}')
    if p.exists():check(digest(p)==expected,f'Hash mismatch: {name}')
for line in (root/'SHA256SUMS.txt').read_text().splitlines():
    expected,name=line.split('  ',1); p=root/name
    check(p.exists() and digest(p)==expected,f'SHA256SUMS mismatch: {name}')
tests=json.loads((root/'test_cases/all_tests.json').read_text(encoding='utf-8'))
n=m['total_tests']; ids=[t['id'] for t in tests]
check(len(tests)==n,'Wrong test count')
check(ids==[f'CFR3-{i:03}' for i in range(1,n+1)],'ID order/gap/duplication')
check(len({t['title'] for t in tests})==n,'Duplicate titles')
check(len({json.dumps([t['steps'],t['expected_results']],ensure_ascii=False) for t in tests})==n,'Duplicate actions and oracles')
for t in tests:
    check(t['initial_status']=='NOT_RUN',f"Not NOT_RUN: {t['id']}")
    check(bool(t['steps']) and bool(t['expected_results']) and bool(t['fixture_requirements']),f"Incomplete: {t['id']}")
    check(all(isinstance(s,str) and s.strip() for s in t['steps']+t['expected_results']),f"Empty step/oracle: {t['id']}")
    check(all(x in ids for x in t['depends_on']),f"Unknown dependency: {t['id']}")
    check(t['execution_mode']=='CUA_ONLY',f"Wrong mode: {t['id']}")
    check(t['suite_id']==m['suite_id'],f"Wrong suite: {t['id']}")
with (root/'test_cases/all_tests.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
check([r['id'] for r in rows]==ids,'CSV ID mismatch')
for t,r in zip(tests,rows):
    for k in ['title','module','difficulty','fixture_requirements','applicability','initial_status']:check(r[k]==t[k],f'CSV mismatch {t["id"]} {k}')
    for k in ['steps','expected_results']:check(r[k].splitlines()==t[k],f'CSV array mismatch {t["id"]} {k}')
coverage=json.loads((root/'coverage.json').read_text(encoding='utf-8'))
check(sum(x['count'] for x in coverage['modules'])==n,'Module counts mismatch')
check(dict(collections.Counter(t['difficulty'] for t in tests))==m['difficulty_counts'],'Difficulty mismatch')
check({s['section'] for s in coverage['source_sections']}==set(range(37)),'Missing source section')
results=json.loads((root/'templates/results.json').read_text(encoding='utf-8'))
check([r['test_id'] for r in results]==ids and all(r['status']=='NOT_RUN' for r in results),'Result template mismatch')
for batch in m['batches']:
    check(batch['count']==int(batch['last_id'][-3:])-int(batch['first_id'][-3:])+1,'Batch count mismatch')
check(sum(b['count'] for b in m['batches'])==n,'Batch totals mismatch')
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'PACKAGE VERIFIED: {n} unique ordered cases; JSON/CSV/coverage/templates/hashes consistent.')
print('APPLICATION TESTS EXECUTED: 0. This check is not a CUA pass result.')

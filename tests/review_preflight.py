#!/usr/bin/env python3
"""Read-only, offline TSIS release evidence inspection. No test-result writes or secrets printed."""
from pathlib import Path
import csv, hashlib, json, re, subprocess
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'src'

def git(*args):
    try:
        return subprocess.run(['git','-C',str(ROOT),*args],capture_output=True,check=False)
    except OSError:
        return None

def rows(path):
    if not path.is_file(): return []
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))

def main():
    files = sorted(f for f in SRC.rglob('*') if f.is_file())
    fp = hashlib.sha256(''.join(str(f.relative_to(SRC))+':'+hashlib.sha256(f.read_bytes()).hexdigest()+'\n' for f in files).encode()).hexdigest()
    print('TSIS read-only review preflight (not a TSIS test result)')
    print('Source SHA-256:',fp,'| files:',len(files),'| bytes:',sum(f.stat().st_size for f in files))
    req = rows(ROOT/'docs/requirements.csv'); tests = rows(ROOT/'docs/tests.csv')
    ac = {r.get('id') for r in req if r.get('type')=='AC'}
    mapped = {r.get('ac_id') for r in tests if r.get('ac_id')}
    print('Requirements:',dict(Counter(r.get('type') for r in req)), '| tests:',len(tests),'| unmapped:',sorted(ac-mapped),'| unknown AC:',sorted(mapped-ac))
    print('Recorded result counts:',dict(Counter(r.get('result') or 'pending' for r in tests)))
    stale=[]; missing=[]
    for r in tests:
        if not r.get('result'): continue
        ev=ROOT/'docs/evidence/qa'/f"{r.get('test_id','')}.txt"
        if not ev.is_file(): missing.append(r.get('test_id')); continue
        if f'Source SHA-256: {fp}\n' not in ev.read_text(encoding='utf-8',errors='replace'): stale.append(r.get('test_id'))
    print('Result evidence missing:',missing,'| fingerprint mismatch:',stale)
    summary=ROOT/'docs/evidence/qa/summary.txt'
    print('Summary matches current source:',summary.is_file() and f'Source SHA-256: {fp}\n' in summary.read_text(encoding='utf-8',errors='replace'))
    required=['README.md','AGENTS.md','LICENSES.md','submission.json','docs/requirements.csv','docs/tests.csv']+[f'docs/{s}.md' for s in ['01_requirements','02_content_privacy','03_design','04_testing','05_ai_review','06_deployment','07_reflection','08_checkpoints']]+[f'ai/exchange-{i:02}.md' for i in range(1,7)]+['docs/diagrams/'+x for x in ['sitemap.mmd','use-case.puml','components.mmd','wireframe-desktop.svg','wireframe-mobile.svg']]+['docs/evidence/initial-prompt.txt','docs/evidence/first-usable-output.zip']+['submission/'+x for x in ['01_Report.pdf','02_Source.txt','03_AI_Evidence.pdf','04_Demo.txt','05_presentation.pptx']]
    print('Required paths absent or empty:',[x for x in required if not (ROOT/x).is_file() or not (ROOT/x).stat().st_size])
    print('Presence does not establish completeness, approvals or transcript accuracy.')
    meta=ROOT/'submission.json'
    try:
        m=json.loads(meta.read_text()); keys={'student_id','full_name','group','site_url','repo_url','release_tag','vibe_platform','vibe_project_url','languages','has_auth','known_limitations'}
        print('Metadata missing keys:',sorted(keys-set(m)),'| empty required fields:',[k for k in ('student_id','full_name','group','site_url','repo_url','vibe_platform') if not m.get(k) or m.get(k) in ('https://','https://github.com/')])
        print('Metadata group/tag/languages/auth shape:',m.get('group') in ('Tue, 13 - 16','Tue, 16 - 19','Thu, 14 - 17') and m.get('release_tag')=='v1.0' and m.get('languages')==['kk','ru','en'] and m.get('has_auth') is False)
    except (OSError,ValueError,TypeError): print('Metadata absent or invalid JSON')
    repo=git('rev-parse','--is-inside-work-tree')
    if not repo or repo.returncode: print('Git history unavailable; T-27 remains unverified.'); return
    head=git('rev-parse','HEAD'); print('HEAD:',head.stdout.decode().strip() if head and not head.returncode else 'unavailable')
    tag=git('rev-parse','--verify','refs/tags/v1.0^{commit}'); print('v1.0 commit:',tag.stdout.decode().strip() if tag and not tag.returncode else 'not present')
    status=git('status','--porcelain'); print('Working tree entries:',len(status.stdout.splitlines()) if status and not status.returncode else 'unknown')
    # Only counts, not matched secret content or possibly sensitive paths.
    commits=git('rev-list','--all','HEAD')
    if not commits or commits.returncode: print('History unavailable.'); return
    commits=commits.stdout.decode().splitlines(); matches=0; path_hits=0; errors=0
    pattern=r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN ([A-Z]+ )?PRIVATE KEY-----|AKIA[0-9A-Z]{16}'
    suspect=re.compile(r'(^|/)(\.env(?:\..*)?|id_rsa|id_ed25519|[^/]*(?:private[-_ ]prompt|transcript|credential)[^/]*)$|\.(pem|p12|pfx|key)$',re.I)
    for c in commits:
        result=git('grep','-I','-l','-E','-e',pattern,c,'--')
        if result is None or result.returncode not in (0,1): errors+=1
        elif result.returncode==0: matches+=len(result.stdout.splitlines())
        tree=git('ls-tree','-r','--name-only','-z',c)
        if tree is None or tree.returncode: errors+=1
        else: path_hits+=sum(bool(suspect.search(x.decode(errors='replace'))) for x in tree.stdout.split(b'\0') if x)
    print('History commits scanned:',len(commits),'| potential secret file/commit matches:',matches,'| suspicious path/commit matches:',path_hits,'| scan errors:',errors)
    print('Limited scan: excludes archive internals, arbitrary secrets, rights, ignored/untracked files, inaccessible remote history and contextual private details. Review manually. No T-27 PASS assigned.')
if __name__=='__main__': main()

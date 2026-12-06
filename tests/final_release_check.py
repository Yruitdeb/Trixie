#!/usr/bin/env python3
"""Final TSIS documentation and release evidence helper. Does not fabricate test results or commit/tag."""
import argparse, ast, csv, hashlib, json, re, shutil, textwrap
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen
ROOT=Path(__file__).resolve().parents[1]; SRC=ROOT/'src'; DOC=ROOT/'docs'; OUT=DOC/'evidence/finalization'; OUT.mkdir(parents=True,exist_ok=True)
META=ROOT/'submission.json'; BASE='https://yruitdeb.github.io/tsis01-24B031023/'

def amend(path, heading, text):
    p=ROOT/path
    if not p.exists(): return
    old=p.read_text(encoding='utf-8'); marker='\n<!-- FINALIZATION_AMENDMENT -->\n'
    p.write_text(old.split(marker,1)[0].rstrip()+marker+'\n## '+heading+'\n\n'+text.strip()+'\n',encoding='utf-8')

def prepare():
    qa=DOC/'evidence/qa'; snapshot=OUT/'pre-final-qa'
    if not snapshot.exists():
        snapshot.mkdir()
        for f in [DOC/'tests.csv',qa/'summary.txt']:
            if f.is_file(): shutil.copy2(f,snapshot/f.name)
    amend('README.md','Final documentation and deployment (2026-12-06)',f'The earlier sections describe historical planning and implementation. Current public portfolio: {BASE}. Repository: https://github.com/Yruitdeb/tsis01-24B031023. GitHub Pages is used with student-reported permission; `.github/workflows/deploy.yml` uploads `./src`. The portrait now exists at `src/assets/profile.jpg`; the public email is the contact method. Run `bash tests/run-qa.sh` for local verification and `bash tests/run-qa.sh --public {BASE}` for hosted checks. Latest actual evidence: `docs/evidence/qa/summary.txt` and `docs/tests.csv`; see `docs/06_deployment.md` and `docs/evidence/finalization/` for release checks. The five final-format files are in `submission/`. No teacher or peer approval is inferred. Tag v1.0 only after reviewing current evidence and committing all final files.')
    amend('AGENTS.md','Release amendment (2026-12-06)',f'Preserve the actual GitHub Pages static deployment, {BASE}, as student-reported permitted alternative hosting. Upload `src/` only. A portrait was added; verify its alt text, local asset, permission and metadata, and re-run final QA. Use actual test results and do not mark peer, translation, history, or teacher checks without evidence.')
    amend('docs/01_requirements.md','Hosting and content amendment (2026-12-06)','The student reports that GitHub Pages is permitted. The deployed release uses GitHub Actions publishing only `src/`; the same HTTPS and privacy requirements apply. The home portrait was added after the last committed refactored test run. It is optional under FR-03; verify it and its rights now. No requirement IDs or acceptance criteria have changed. Teacher checkpoint evidence remains unavailable.')
    amend('docs/03_design.md','Implemented architecture and release amendment (2026-12-06)','Actual shared assets are `src/style.css`, `src/script.js` and `src/translations.js`; the local favicon is `src/assets/favicon.svg` and home portrait is `src/assets/profile.jpg`. The website is published using GitHub Actions to GitHub Pages; the student reports this alternative is allowed. All five static HTML files and eight sections remain. The original wireframes and UML are planning artifacts; the portrait now appears above the terminal summary in the home panel. Current component diagram paths reflect deployment.')
    amend('docs/02_content_privacy.md','Added portrait (2026-12-06)','The student added `src/assets/profile.jpg` to the home page. The source contains a localized alt binding and CSS grayscale treatment. The actual photographer/rightsholder, permission and removal of private image metadata have not been independently verified; record these before claiming privacy/licensing completion. No raw transcript is included in the submission package.')
    amend('LICENSES.md','Final asset inventory amendment (2026-12-06)','| Item | Source | Owner / permission / license |\n|---|---|---|\n| `src/assets/profile.jpg` | Student-supplied local portrait, added to public site | Photographer/rights holder and applicable permission/license not confirmed. Student must confirm publishing rights and metadata removal before release. |\n\nEarlier portrait-absence statements are historical; the actual photograph is now present. No project-wide open-source license is inferred.')
    amend('docs/05_ai_review.md','Finalization follow-up (2026-12-06)','The committed refactored QA run at 20:47:43 UTC+5 was retrieved: 27 PASS, 0 FAIL, 5 pending; source hash cc0ea25b84a9bb49b2ece69495606ba419f4f92dca34de58fc8715bb152300ea. The portrait was added afterwards, so R-01 requires fresh evidence. R-03 documentation package was generated; R-04 public page reachability independently observed, hosted interaction and file identity require local checks. R-02, R-05 and R-06 remain subject to genuine verification. The disposition table is AI-proposed, not independent student approval.')
    m=DOC/'diagrams/components.mmd'
    if m.exists():
        t=m.read_text().replace('manual upload src only','GitHub Actions upload src only').replace('InfinityFree static HTTPS host','GitHub Pages static HTTPS host').replace('app.js','script.js').replace('styles.css','style.css').replace('Optional approved local portrait','Local portrait / assets/profile.jpg')
        m.write_text(t,encoding='utf-8')
    runner=ROOT/'tests/qa_runner.py'
    if runner.exists():
        text=runner.read_text(); revised=text.replace('{imgs} img elements (portrait not supplied; no img alt to exercise).','{imgs} img elements; alt attributes checked.')
        revised=revised.replace("return 'Intro and both CTA targets agree with inventory; optional portrait absent.'", "return 'Intro and both CTA targets agree with inventory; portrait present: '+str(bool(s.select_one('img.profile-photo')))+'.'")
        ast.parse(revised)
        if revised!=text: runner.write_text(revised,encoding='utf-8')
    print('Documentation amendments applied. Original baseline and earlier AI logs preserved. Test descriptions corrected for portrait; no result set.')

def fingerprint():
    files=sorted(p for p in SRC.rglob('*') if p.is_file())
    return hashlib.sha256(''.join(str(p.relative_to(SRC))+':'+hashlib.sha256(p.read_bytes()).hexdigest()+'\n' for p in files).encode()).hexdigest()

def verify():
    fp=fingerprint(); rows=list(csv.DictReader((DOC/'tests.csv').open(encoding='utf-8'))); stamp=datetime.now().astimezone().isoformat(timespec='seconds')
    status={}; stale=[]
    for r in rows:
        tid=r['test_id']; evidence=DOC/'evidence/qa'/f'{tid}.txt'; result=r['result']
        if result in ('PASS','FAIL') and evidence.is_file() and f'Source SHA-256: {fp}\n' in evidence.read_text(encoding='utf-8',errors='replace'):
            status[tid]=result
        else:
            status[tid]='PENDING'
            if result: stale.append(tid)
    counts=Counter(status.values())
    comparisons=[]
    files=sorted(p for p in SRC.rglob('*') if p.is_file() and not any(part.startswith('.') for part in p.relative_to(SRC).parts))
    tasks=[('',SRC/'index.html')]+[(p.relative_to(SRC).as_posix(),p) for p in files]
    for name,p in tasks:
        try:
            url=BASE+quote(name,safe='/'); request=Request(url,headers={'Accept-Encoding':'identity','Cache-Control':'no-cache','User-Agent':'TSIS-release-verification/1.0'})
            with urlopen(request,timeout=12) as res:
                content=res.read(10*1024*1024+1); actual=res.geturl(); code=res.status
            if code==200 and urlsplit(actual).scheme=='https' and content==p.read_bytes(): result='MATCH'
            else: result='MISMATCH'
        except Exception as exc: result='UNVERIFIED ('+type(exc).__name__+')'
        comparisons.append((name or '(public root)',result))
    matched=sum(v=='MATCH' for _,v in comparisons)
    lines=[f'Actual final release check: {stamp}',f'Source SHA-256: {fp}',f'Current evidence: {counts["PASS"]} PASS | {counts["FAIL"]} FAIL | {counts["PENDING"]} pending ({len(rows)} total)',f'Stale or absent evidence not counted: {", ".join(stale) or "none"}',f'Public byte comparison (including root): {matched}/{len(comparisons)} exact matches',*['  '+n+': '+v for n,v in comparisons], 'Current per-test results: '+', '.join(t+' '+v for t,v in sorted(status.items())), 'Pending tests: '+(', '.join(k for k,v in status.items() if v=='PENDING') or 'none'), 'Failed tests: '+(', '.join(k for k,v in status.items() if v=='FAIL') or 'none'), 'Byte comparison is not T-16. Only runner evidence establishes T-16. Peer, teacher and permission facts require real human evidence.']
    (OUT/'final-release-check.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    amend('docs/06_deployment.md','Local final verification (actual run)', '\n\n'.join(lines[:5]+lines[-4:])+'\n\nSee `docs/evidence/finalization/final-release-check.txt` for individual asset comparisons.')
    # Update the metadata and demo only from current actual evidence, preserving non-test limitations.
    meta=json.loads(META.read_text()); keep=[x for x in meta['known_limitations'] if not x.startswith(('Final portrait-bearing source requires','T-16 hosted interaction/asset verification','Latest local verification:','Public release byte comparison:','Final-source verification:'))]
    keep.insert(0,f'Latest local verification: {counts["PASS"]} PASS, {counts["FAIL"]} FAIL, {counts["PENDING"]} pending on source SHA-256 {fp}.')
    if counts['PENDING']: keep.insert(1,'Final-source verification: pending tests '+', '.join(k for k,v in status.items() if v=='PENDING')+'.')
    if counts['FAIL']: keep.insert(1,'Final-source verification: failing tests '+', '.join(k for k,v in status.items() if v=='FAIL')+'.')
    if matched!=len(comparisons): keep.insert(1,f'Public release byte comparison: only {matched}/{len(comparisons)} exact matches; investigate mismatches or unavailable responses.')
    meta['known_limitations']=keep; META.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (ROOT/'submission/04_Demo.txt').write_text(f'URL: {BASE}\nCommit: v1.0 (intended final release tag; check git rev-parse v1.0 after final commit)\nTest credentials: not required\nAuthentication: none\nKnown limitations:\n'+''.join('- '+s+'\n' for s in keep),encoding='utf-8')
    print('\n'.join(lines))
    return lines, counts, fp, matched, len(comparisons), status

def refresh_report(lines,counts,fp,matched,total,status):
    # Append a clearly dated latest verification page; historical pages remain valid snapshots.
    import io
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from pypdf import PdfReader,PdfWriter
    from pptx import Presentation
    from pptx.util import Inches,Pt
    from pptx.dml.color import RGBColor
    buff=io.BytesIO(); c=canvas.Canvas(buff,pagesize=A4); c.setFont('Helvetica-Bold',19);c.drawString(48,790,'Final local verification addendum'); c.setFont('Helvetica',9);c.drawString(48,772,'Current evidence supersedes historical test-status statements in this report.'); y=746
    for l in lines:
        for part in textwrap.wrap(l,105,break_long_words=True,break_on_hyphens=False) or ['']:
            if y<54: c.showPage();c.setFont('Helvetica',9);y=790
            c.drawString(48,y,part.encode('ascii','replace').decode());y-=12
        y-=3
    c.save(); buff.seek(0); p=ROOT/'submission/01_Report.pdf'; original=PdfReader(str(p)); writer=PdfWriter()
    for pg in original.pages[:14]: writer.add_page(pg)
    for pg in PdfReader(buff).pages: writer.add_page(pg)
    temp=p.with_suffix('.tmp.pdf');writer.write(str(temp));temp.replace(p)
    f=ROOT/'submission/05_presentation.pptx'; prs=Presentation(str(f)); target=None
    for sl in prs.slides:
        if any(getattr(sh,'text','')=='Final local verification' for sh in sl.shapes):target=sl;break
    if target is None: target=prs.slides.add_slide(prs.slide_layouts[0])
    else:
        for sh in list(target.shapes): sh._element.getparent().remove(sh._element)
    target.background.fill.solid();target.background.fill.fore_color.rgb=RGBColor(16,20,24)
    for txt,y,size,col in [('Final local verification',.6,33,(103,217,237)),(f'{counts["PASS"]} PASS / {counts["FAIL"]} FAIL / {counts["PENDING"]} pending on current source',1.6,25,(220,227,233)),(f'Hosted exact file matches: {matched}/{total} (including public root)',2.6,23,(220,227,233)),('Pending: '+(', '.join(t for t,v in status.items() if v=='PENDING') or 'none'),3.6,20,(170,184,196)),('Failed: '+(', '.join(t for t,v in status.items() if v=='FAIL') or 'none'),4.5,20,(170,184,196)),('Full fingerprint and evidence: docs/evidence/finalization/final-release-check.txt',5.6,16,(170,184,196))]:
        box=target.shapes.add_textbox(Inches(.6),Inches(y),Inches(12.1),Inches(.85));tf=box.text_frame;tf.word_wrap=True; par=tf.paragraphs[0];par.text=txt;par.font.name='Aptos';par.font.size=Pt(size);par.font.color.rgb=RGBColor(*col)
    prs.save(str(f)); print('Final report and presentation updated from current evidence.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--prepare',action='store_true');p.add_argument('--verify',action='store_true');p.add_argument('--refresh-report',action='store_true');a=p.parse_args()
    if a.prepare: prepare()
    if a.verify:
        result=verify()
        if a.refresh_report: refresh_report(*result)

#!/usr/bin/env python3
"""TSIS QA runner. Static and Playwright checks; writes only observed results.
Run from repository root: python3 tests/qa_runner.py [--static|--browser|--public URL]
"""
import argparse, csv, hashlib, json, re, sys, threading, functools, shutil, subprocess
from datetime import datetime
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit, urljoin, unquote
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]; SRC=ROOT/'src'; DOC=ROOT/'docs'; EVID=DOC/'evidence/qa'; CSV=DOC/'tests.csv'
PAGES=['index.html','education.html','projects.html','about.html','contact.html']; LANGS=['en','ru','kk']; THEMES=['dark','light']; COLS=['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']
D=json.loads((SRC/'translations.js').read_text().split('const translations =',1)[1].strip().rstrip(';'))
SOUP={p:BeautifulSoup((SRC/p).read_text(encoding='utf-8'),'html.parser') for p in PAGES}
SRCFILES=[p for p in SRC.rglob('*') if p.is_file()]; SOURCE_HASH=hashlib.sha256(''.join(str(p.relative_to(SRC))+':'+hashlib.sha256(p.read_bytes()).hexdigest()+'\n' for p in sorted(SRCFILES)).encode()).hexdigest()
CASES={}; CURRENT=None

def case(n,ac,cat,steps,expected,mode):
 def wrap(fn):
  CASES[f'T-{n:02}']=(ac,cat,steps,expected,mode,fn); return fn
 return wrap

def check(ok,msg):
 if not ok: raise AssertionError(msg)

def nodes(s,key): return s.select(f'[data-i18n="{key}"]')
def node(s,key):
 a=nodes(s,key); check(len(a)>0,f'Missing {key}'); return a[0]
def txt(s,key): return node(s,key).get_text(strip=True)

def open_page(page,base,p):
 r=page.goto(urljoin(base,p),wait_until='load',timeout=10000); check(r and r.ok,f'{p}: HTTP {r.status if r else "no response"}'); return r

def select_lang(page,lang):
 page.get_by_test_id('lang-'+lang).click(timeout=3000); check(page.locator('html').get_attribute('lang')==lang,f'HTML lang not {lang}')
def select_theme(page,theme):
 if page.locator('html').get_attribute('data-theme')!=theme: page.locator('#theme-toggle').click(timeout=3000)
 check(page.locator('html').get_attribute('data-theme')==theme,f'Theme not {theme}')

def browser_lang(b,base,lang):
 with b.new_context() as c:
  p=c.new_page()
  for name in PAGES:
   open_page(p,base,name); select_lang(p, 'ru' if lang=='en' else 'en'); old=p.url; select_lang(p,lang)
   check(p.url==old,f'Navigation changed on switch: {name}')
   for selector,attr,keyattr in [('[data-i18n]','textContent','data-i18n'),('[data-i18n-aria]','aria-label','data-i18n-aria'),('[data-i18n-content]','content','data-i18n-content'),('[data-i18n-alt]','alt','data-i18n-alt')]:
    for item in p.locator(selector).all():
     key=item.get_attribute(keyattr); actual=item.text_content() if attr=='textContent' else item.get_attribute(attr); check(actual==D[lang][key],f'{name} {lang} {key} differs')
   check(p.title()==D[lang][name.split('.')[0]+'Title'],f'{name}: title')
   check(p.get_by_test_id('lang-'+lang).get_attribute('aria-pressed')=='true','Selected language state')
   check(all(x.get_attribute('alt') is not None for x in p.locator('img').all()),'Image alt missing')
 return f'All 5 pages switched to {lang}; bound content, labels, metadata, alt when present and same URL checked.'

@case(1,'','load','Open all five pages in a clean Chromium context; inspect HTTP status, main and JS errors.','All pages HTTP 200, main visible, no uncaught errors.','browser')
def load(b,base):
 with b.new_context() as c:
  p=c.new_page(); errors=[]; p.on('pageerror',lambda e:errors.append(str(e)))
  for n in PAGES: check(open_page(p,base,n).status==200 and p.locator('main').is_visible(),n)
  check(not errors,str(errors))
 return '5 pages loaded; main visible; no uncaught page errors.'

@case(2,'','content','Parse five HTML files and collect required data-section markers.','Exactly the eight required markers, each present once.','static')
def sections():
 actual=[x['data-section'] for s in SOUP.values() for x in s.select('[data-section]')]; exp=['intro','education','subjects','activities','projects','plans','contact','privacy']; check(sorted(actual)==sorted(exp),str(actual)); return '8/8 unique markers: '+', '.join(sorted(actual))

@case(3,'AC-02','navigation','From each page click each of the five nav links; check destination and aria-current.','25 paths succeed; Projects and Contact reachable in one action; current page marked.','browser')
def nav(b,base):
 with b.new_context() as c:
  p=c.new_page()
  for start in PAGES:
   for target in PAGES:
    open_page(p,base,start); p.locator(f'nav a[href="{target}"]').click(); p.wait_for_url('**/'+target); check(p.locator('nav a[aria-current="page"]').count()==1 and p.locator('nav a[aria-current="page"]').get_attribute('href')==target,target)
 return '25 navigation paths with active link checked.'

@case(4,'AC-01','language','Select KK on all five pages; compare every translated binding, title, label and URL.','All essential bindings match KK dictionary; lang=kk; URL unchanged.','browser')
def kk(b,base): return browser_lang(b,base,'kk')
@case(5,'AC-01','language','Select RU on all five pages; compare translated bindings, title, label and URL.','All essential bindings match RU dictionary; lang=ru; URL unchanged.','browser')
def ru(b,base): return browser_lang(b,base,'ru')
@case(6,'AC-01','language','Switch from RU to EN on all pages; compare bindings, title, labels and URL.','All essential bindings match EN dictionary; lang=en; URL unchanged.','browser')
def en(b,base): return browser_lang(b,base,'en')
@case(7,'AC-01','language','On each main page select each of EN, RU, KK; inspect root lang and selection state.','Correct lang and exactly one pressed language button for every selection.','browser')
def lang_attr(b,base):
 with b.new_context() as c:
  p=c.new_page()
  for n in PAGES:
   open_page(p,base,n)
   for l in LANGS:
    select_lang(p,l); check(p.locator('[data-language][aria-pressed="true"]').count()==1,'Multiple active languages'); check(p.get_by_test_id('lang-'+l).get_attribute('aria-pressed')=='true','Wrong active language')
 return '15 page/language combinations checked.'

@case(8,'AC-11','responsive','At 375 and 320px inspect all 5 pages, all 3 languages, both themes; check document width and visible control geometry.','No horizontal overflow; visible navigation and settings controls fit the viewport.','browser')
def mobile(b,base): return responsive(b,base,[375,320])
@case(9,'AC-11','responsive','Repeat all pages/languages/themes at 768 and 1440px.','No horizontal overflow; navigation and settings controls fit.','browser')
def desktop(b,base): return responsive(b,base,[768,1440])
def responsive(b,base,widths):
 count=0
 with b.new_context() as c:
  p=c.new_page()
  for w in widths:
   p.set_viewport_size({'width':w,'height':900})
   for n in PAGES:
    open_page(p,base,n)
    for l in LANGS:
     select_lang(p,l)
     for t in THEMES:
      select_theme(p,t); dims=p.evaluate('''() => ({width:document.documentElement.clientWidth, scroll:document.documentElement.scrollWidth, controls:[...document.querySelectorAll('nav a, .controls button')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.right,r.width,r.height]})})'''); check(dims['scroll']<=dims['width'],f'{n} {w} {l} {t} overflow: {dims}'); check(all(x[0]>=-1 and x[1]<=w+1 and x[2]>0 and x[3]>0 for x in dims['controls']),f'{n} {w} {l} {t}: clipped control'); count+=1
      if n=='index.html' and l=='kk' and t=='dark' and w in (375,1440): p.screenshot(path=str(EVID/f'viewport-{w}-kk-dark.png'),full_page=True)
 return f'{count} viewport/page/language/theme combinations checked.'

@case(10,'AC-12','accessibility','Use Tab on every page in both themes; verify all visible links/buttons are reachable and outline visible; activate a language button and skip link by keyboard.','All controls reached, visible focus; keyboard language switching and skip navigation work.','browser')
def keyboard(b,base):
 with b.new_context() as c:
  p=c.new_page()
  for n in PAGES:
   for t in THEMES:
    open_page(p,base,n); select_theme(p,t)
    targets=p.locator('a[href],button').evaluate_all('(es)=>es.filter(e=>e.getClientRects().length).map((e,i)=>{e.dataset.qaTab=String(i);return String(i)})'); p.evaluate('document.activeElement.blur(); document.body.tabIndex=-1; document.body.focus()'); seen=set()
    for _ in range(len(targets)+4):
     p.keyboard.press('Tab'); v=p.evaluate('''() => {const e=document.activeElement,s=getComputedStyle(e);return [e.dataset.qaTab??null,s.outlineStyle,parseFloat(s.outlineWidth)]}''')
     if v[0] is not None: seen.add(v[0]); check(v[1]!='none' and v[2]>=2,f'{n} {t}: no visible outline')
    check(set(targets)<=seen,f'{n} {t}: missing tabs {set(targets)-seen}')
    p.get_by_test_id('lang-kk').focus(); p.keyboard.press('Enter'); check(p.locator('html').get_attribute('lang')=='kk','Keyboard language activation'); p.locator('.skip-link').focus(); p.keyboard.press('Enter'); check(p.evaluate('document.activeElement.id')=='main','Skip link did not focus main')
 return 'All 5 pages × 2 themes: tab reachability, outline, language and skip activation checked.'

@case(11,'AC-12','accessibility','Inspect HTML landmarks, heading order, skip target and image alt attributes.','One main/h1/header/footer/nav per page; no skipped heading levels; all img alt present.','static')
def semantic():
 imgs=0
 for n,s in SOUP.items():
  for tag in ('main','h1','header','footer','nav'): check(len(s.select(tag))==1,f'{n}: {tag} count')
  prev=0
  for h in s.select('h1,h2,h3,h4,h5,h6'):
   level=int(h.name[1]); check(level<=prev+1,f'{n}: skipped level to {h.name}'); prev=level
  check(s.select_one('a.skip-link[href="#main"]') and s.select_one('main#main'),f'{n}: skip target')
  for img in s.select('img'): imgs+=1; check(img.has_attr('alt') and (img['alt'].strip() or img.get('role')=='presentation'),f'{n}: alt')
 return f'5 pages: landmarks, headings and skip links valid; {imgs} img elements; alt attributes checked.'

@case(12,'','links','Resolve relative href/src and local fragment targets from each HTML file.','All local files/fragments exist; no insecure URL; mailto is authorized.','static')
def links():
 count=0
 for n,s in SOUP.items():
  for e in s.select('[href],[src]'):
   raw=e.get('href',e.get('src')); u=urlsplit(raw); count+=1
   if u.scheme=='mailto': check(raw=='mailto:yruitdeb@gmail.com','Unexpected email'); continue
   if u.scheme or u.netloc: check(u.scheme=='https',f'Insecure or unknown {raw}'); continue
   p=(SRC/unquote(u.path or n)).resolve(); check(p.is_relative_to(SRC) and p.is_file(),f'{n}: missing {raw}')
   if u.fragment: check(BeautifulSoup(p.read_text(),'html.parser').find(id=unquote(u.fragment)) is not None,f'{n}: broken fragment {raw}')
 return f'{count} href/src references checked locally. External reachability and mail-client delivery not tested.'

@case(13,'AC-01','metadata','Inspect HTML default lang, charset, viewport, title, description and translation bindings.','All 5 pages have en, UTF-8, responsive viewport, meaningful localized title/description keys.','static')
def metadata():
 titles=set()
 for n,s in SOUP.items():
  check(s.html.get('lang')=='en' and s.select_one('meta[charset]')['charset'].lower()=='utf-8',n)
  check('width=device-width' in s.select_one('meta[name=viewport]')['content'],n)
  t=s.title; titles.add(t.text); check(t.text==D['en'][n.split('.')[0]+'Title'] and bool(t.get('data-i18n')),n)
  m=s.select_one('meta[name=description]'); check(m['content'] and m['data-i18n-content'] in D['en'],n)
 check(len(titles)==5,'Nonunique title'); return 'All five page heads have required default metadata and localization bindings.'

@case(14,'AC-13','security','Scan deployable files for common secrets, student IDs, insecure assets, restricted documents, tracking and forms.','No matched private data/secrets, restricted file types, external scripts or forms.','static')
def privacy_src():
 bad=[]
 for f in SRCFILES:
  if f.name=='.gitkeep': continue
  if f.suffix.lower() not in {'.html','.css','.js','.svg','.webp','.png','.jpg','.jpeg','.ico'}: bad.append(f'Unexpected file: {f.name}'); continue
  if f.suffix.lower() not in {'.html','.css','.js','.svg'}: continue
  t=f.read_text(); patterns=[r'\b\d{2}[A-Z]\d{6}\b',r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]{20,}',r'-----BEGIN [A-Z ]*PRIVATE KEY-----',r'(?i)(?:api[_-]?key|password|secret|token)\s*[:=]\s*["\'][^"\']{8,}',r'(?i)https?://(?:www\.)?(?:google-analytics|googletagmanager|doubleclick)\.',r'(?i)(?:src|href)\s*=\s*["\']http://']
  for i,pat in enumerate(patterns):
   if re.search(pat,t): bad.append(f'{f.name}: pattern {i+1}')
 for n,s in SOUP.items():
  if s.select('form,input[type=password],iframe,script[src^="http"],script[src^="//"]'): bad.append(n+': prohibited element')
 check(not bad,'; '.join(bad)); return 'Deployable files passed limited pattern/element scan; history, image rights and all possible secrets require independent review.'

@case(15,'AC-17','compatibility','In Chromium and Firefox at 1440 and 375px open each page, switch language/theme, follow nav; collect errors.','Both browser engines complete all checks without errors.','both')
def compatibility(b,base):
 with b.new_context() as c:
  p=c.new_page(); errors=[]; p.on('pageerror',lambda e:errors.append(str(e))); p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  for w in (1440,375):
   p.set_viewport_size({'width':w,'height':900})
   for n in PAGES:
    open_page(p,base,n)
    for l in LANGS: select_lang(p,l)
    for t in THEMES: select_theme(p,t)
    p.locator('nav a[href="contact.html"]').click(); p.wait_for_url('**/contact.html'); check(p.locator('html').get_attribute('lang')=='kk' and p.locator('html').get_attribute('data-theme')=='light','Settings lost')
  check(not errors,str(errors))
 return '10 page/viewport combinations per engine; switches, navigation and console checked.'

@case(16,'AC-14','deployment','On supplied public HTTPS URL open five pages, switch each locale and theme, verify navigation, assets, mixed content and console.','Public HTTPS pages and local assets load; no mixed content, broken essential links or errors.','public')
def deployed(b,base):
 check(urlsplit(base).scheme=='https' and urlsplit(base).hostname not in ('localhost','127.0.0.1'), 'Public HTTPS URL required')
 with b.new_context() as c:
  p=c.new_page(); errors=[]; p.on('pageerror',lambda e:errors.append('pageerror')); p.on('console',lambda m:errors.append('console error: '+m.text) if m.type=='error' else None); p.on('requestfailed',lambda r:errors.append('request failed: '+r.url)); p.on('response',lambda r:errors.append(f'HTTP {r.status}: {r.url}') if r.status>=400 else None); p.on('request',lambda r:errors.append('insecure request: '+r.url) if urlsplit(r.url).scheme=='http' else None)
  for w in (375,1440):
   p.set_viewport_size({'width':w,'height':900})
   for n in PAGES:
    open_page(p,base,n); check(p.url.startswith('https://'),'HTTPS lost')
    for l in LANGS:
     select_lang(p,l)
     for t in THEMES: select_theme(p,t); check(p.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth'),f'{n} overflow')
    for a in p.locator('a[href],link[href],script[src],img[src]').all():
     href=a.get_attribute('href') or a.get_attribute('src'); u=urljoin(p.url,href)
     if urlsplit(u).scheme in ('https','http'):
      check(urlsplit(u).scheme=='https',f'Insecure {u}'); r=c.request.get(u,timeout=10000); check(r.ok and r.url.startswith('https://'),f'Link {r.status} {u}')
    check(not errors,str(errors))
    if n=='index.html': p.screenshot(path=str(EVID/f'public-{w}.png'),full_page=True)
 return 'Public HTTPS: 5 pages × 2 widths × 3 locales × 2 themes; links and request errors checked. Mail delivery not exercised.'

@case(17,'AC-03','content','Inspect home introduction against owner-supplied inventory and project/contact CTA hrefs.','Full name, third-year CSS, embedded/space focus, correct CTA targets.','static')
def intro():
 s=SOUP['index.html']; check(txt(s,'name')=='Yerdauit Yerlanuly','Name mismatch'); v=txt(s,'intro'); check(all(x in v for x in ['Third-year','Computer Systems and Software','embedded systems','space technology']),'Missing focus'); check(node(s,'viewProjects')['href']=='projects.html' and node(s,'getContact')['href']=='contact.html','CTA mismatch'); return 'Intro and both CTA targets agree with inventory; portrait present: '+str(bool(s.select_one('img.profile-photo')))+'.'

@case(18,'AC-04','content','Inspect education content and course grouping, then compare expected data keys across three dictionaries.','KBTU, CSS third year, school 54, 2024; courses 1–12 completed and 13–17 current.','static')
def education():
 s=SOUP['education.html']; check('KBTU' in txt(s,'university') and 'CSS' in txt(s,'major') and 'Third year' in txt(s,'major') and '54' in txt(s,'school') and '2024' in txt(s,'schoolDate'),'Education mismatch')
 for group,ids in [('completedCourses',range(1,13)),('currentCourses',range(13,18))]:
  h=node(s,group); actual=[x.get('data-i18n') for x in h.find_parent('article').select('li')]; check(actual==[f'course{i}' for i in ids],f'{group}: {actual}')
  for l in LANGS: check(all(D[l].get(k) for k in [group]+actual),'Missing course translation')
 return '12 completed and 5 current selected courses correctly grouped; education matches inventory. Owner linguistic/factual review pending.'

@case(19,'AC-05','content','Compare five project entries/statuses and C/RE experience with content inventory.','Tetris/CTF completed, calendar/rover ongoing, OS planned; rover team; basic C and RE fundamentals.','static')
def projects():
 s=SOUP['projects.html']; expected={'tetris':('personal','completed'),'calendar':('personal','ongoing'),'ctf':('learning','completed'),'rover':('team','ongoing'),'os':('personal','planned')}
 for k,(kind,status) in expected.items():
  a=node(s,k).find_parent('article'); check(a.select_one('.kind')['data-i18n']==kind and a.select_one('.status')['data-i18n']==status,k)
 check('basic C' in txt(s,'programmingDesc') and 'fundamentals' in txt(s,'securityDesc') and 'software team' in txt(s,'roverDesc'),'Overstated or missing experience'); return '5 project status/type labels match inventory; basic C/RE and rover team role preserved.'

@case(20,'AC-06','content','Compare About activities and goals with owner inventory.','KunTech/rover membership, hobbies, satellite/embedded/rocket learning plans visible.','static')
def about():
 s=SOUP['about.html']; check('KunTech' in txt(s,'clubDesc') and 'software team' in txt(s,'clubDesc'),'Club mismatch'); check(all(k in txt(s,'interestsDesc') for k in ['reading','walking','knitting','gaming']),'Hobbies missing'); check('space industry' in txt(s,'plansLead') and 'satellite' in txt(s,'satellite') and 'embedded' in txt(s,'embedded') and 'rocket engines' in txt(s,'rocket'),'Plans mismatch'); return 'Activities, hobbies and future plans agree with supplied inventory.'

@case(21,'AC-07','contact','Inspect contact href and privacy copy; verify locale keys and absence of unverified GitHub links.','Authorized mailto, readable privacy in 3 languages, no invented GitHub URL.','static')
def contact():
 s=SOUP['contact.html']; check(s.select_one('a[href^="mailto:"]')['href']=='mailto:yruitdeb@gmail.com','Email mismatch'); check('local' in txt(s,'privacyBody') and all(D[l].get('privacyBody') for l in LANGS),'Privacy missing'); check(not any('github.com' in a.get('href','') for a in s.select('a[href]')),'Unverified GitHub link: review manually if supplied'); return 'Authorized email present; privacy keys present in all locales; GitHub profile omitted because URL unconfirmed.'

@case(22,'AC-08','theme','Toggle dark/light on all pages; verify root theme, button state and computed background.','Both palettes apply, aria-pressed reflects dark state.','browser')
def themes(b,base):
 with b.new_context() as c:
  p=c.new_page()
  for n in PAGES:
   open_page(p,base,n)
   for t,color in [('dark','rgb(16, 20, 24)'),('light','rgb(225, 228, 231)')]:
    select_theme(p,t); check(p.evaluate('getComputedStyle(document.body).backgroundColor')==color,'Background mismatch'); check(p.locator('#theme-toggle').get_attribute('aria-pressed')==str(t=='dark').lower(),'Theme state')
 return '10 page/theme combinations: computed background and aria state verified.'

@case(23,'AC-09','persistence','Fresh visit, select RU/light, navigate and reload; clear storage, reload.','Default EN/dark; preferences survive navigation/reload; defaults restored after clear.','browser')
def persistence(b,base):
 with b.new_context() as c:
  p=c.new_page(); open_page(p,base,'index.html'); check(p.locator('html').get_attribute('lang')=='en' and p.locator('html').get_attribute('data-theme')=='dark','Wrong defaults'); select_lang(p,'ru'); select_theme(p,'light'); p.locator('nav a[href="education.html"]').click(); p.wait_for_url('**/education.html')
  for _ in range(2):
   check(p.locator('html').get_attribute('lang')=='ru' and p.locator('html').get_attribute('data-theme')=='light','Lost preferences'); p.reload()
  p.evaluate('localStorage.clear()'); p.reload(); check(p.locator('html').get_attribute('lang')=='en' and p.locator('html').get_attribute('data-theme')=='dark','Defaults not restored')
 return 'Persistence and reset checked.'

@case(24,'AC-10','error handling','Disable JS; open and navigate. Block localStorage methods; test language/theme. Seed invalid preferences; reload. Check missing requests.','English fallback works; blocked storage and invalid values do not crash; no missing optional files.','browser')
def fallback(b,base):
 with b.new_context(java_script_enabled=False) as c:
  p=c.new_page()
  for n in PAGES: open_page(p,base,n); check(p.locator('main h1').is_visible() and p.locator('nav').is_visible() and p.locator('html').get_attribute('lang')=='en',n)
  p.locator('nav a[href="projects.html"]').click(); p.wait_for_url('**/projects.html')
 with b.new_context() as c:
  c.add_init_script("Storage.prototype.getItem=function(){throw new Error('blocked')}; Storage.prototype.setItem=function(){throw new Error('blocked')}"); p=c.new_page(); errors=[]; p.on('pageerror',lambda e:errors.append(str(e))); p.on('response',lambda r:errors.append(str(r.status)) if r.status>=400 else None); p.on('requestfailed',lambda r:errors.append(r.url)); open_page(p,base,'index.html'); select_lang(p,'kk'); select_theme(p,'light'); check(not errors,str(errors))
 with b.new_context() as c:
  p=c.new_page(); open_page(p,base,'index.html'); p.evaluate("localStorage.setItem('portfolio.language','bad');localStorage.setItem('portfolio.theme','bad')"); p.reload(); check(p.locator('html').get_attribute('lang')=='en' and p.locator('html').get_attribute('data-theme')=='dark','Invalid preference fallback')
 return 'Disabled JS, blocked storage and invalid stored preferences checked.'

@case(25,'AC-15','performance','Cold browser context per page; measure loaded first-party HTML/CSS/JS/image response body sizes and network origins.','Each page <=512000 bytes; no remote dependencies or autoplay.','browser')
def payload(b,base):
 sizes=[]
 for n in PAGES:
  with b.new_context() as c:
   p=c.new_page(); responses=[]; p.on('response',lambda r:responses.append(r)); open_page(p,base,n); total=0
   for r in responses:
    check(urlsplit(r.url).netloc==urlsplit(base).netloc,f'Remote resource {r.url}')
    if r.request.resource_type in ('document','stylesheet','script','image','font'): total+=len(r.body())
   check(total<=500*1024,f'{n}: {total}'); check(p.locator('[autoplay]').count()==0,'Autoplay'); sizes.append(f'{n}: {total} B')
 return 'Uncompressed response-body budget (conservative for compressed transfer): '+ '; '.join(sizes)

@case(26,'AC-16','maintainability','Check shared files, locale key parity, every translation binding, default HTML equality and JS syntax when Node exists.','Five pages share CSS/JS; identical locale keys; valid bindings; source served without build.','static')
def maintain():
 check(set(D)==set(LANGS) and all(set(D[l])==set(D['en']) and all(isinstance(v,str) and v.strip() for v in D[l].values()) for l in LANGS),'Locale mismatch'); bindings=0
 for n,s in SOUP.items():
  check(s.select_one('link[rel=stylesheet][href="style.css"]') and [e['src'] for e in s.select('script[src]')]==['translations.js','script.js'],n)
  for attr,baseattr in [('data-i18n',None),('data-i18n-aria','aria-label'),('data-i18n-content','content'),('data-i18n-alt','alt')]:
   for el in s.select(f'[{attr}]'):
    k=el[attr]; check(k in D['en'],f'{n}: {k}'); actual=el.get(baseattr) if baseattr else el.get_text(); check(actual==D['en'][k],f'{n}: {k} baseline mismatch'); bindings+=1
  for l in LANGS: check(len(s.select(f'button[data-testid="lang-{l}"]'))==1,f'{n}: language marker')
 if shutil.which('node'):
  for f in ['script.js','translations.js']: subprocess.run(['node','--check',str(SRC/f)],check=True,capture_output=True)
 return f'5 shared shells; {len(D["en"])} keys per locale; {bindings} bindings match EN; Node syntax '+('checked' if shutil.which('node') else 'not checked (Node unavailable)')+'. No build dependencies.'

@case(27,'AC-13','repository security','Review actual public repo tracked files, changes and commit history for secrets, private attachments, IDs outside mandated metadata, licenses and image permissions.','No prohibited material found; any findings remedied before publishing.','manual')
def history(): pass
@case(28,'AC-12','manual usability','Another person opens website, navigates to Projects and Contact, switches language/theme, uses mobile width and reports any usability issue.','Other person can perform tasks; real observations recorded, including defects.','manual')
def peer(): pass
@case(29,'AC-01','translation review','Owner reads EN/RU/KK text on all pages and compares content to inventory; check Kazakh/Cyrillic, metadata and factual claims.','Accurate, complete natural translations; no false claims.','manual')
def linguistic(): pass
@case(30,'AC-12','contrast','Compute WCAG ratios of actual CSS design tokens for text, muted text, links, button borders and focus on relevant backgrounds.','Text >=4.5:1; control border/focus >=3:1 against adjacent backgrounds.','static')
def contrast():
 css=(SRC/'style.css').read_text(); ratios=[]; bad=[]
 def lum(h):
  v=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip([.2126,.7152,.0722],v))
 for theme,selector in [('dark',r':root\s*\{([^}]+)\}'),('light',r':root\[data-theme="light"\]\s*\{([^}]+)\}')]:
  vals=dict(re.findall(r'--([\w-]+):\s*(#[0-9a-fA-F]{6})',re.search(selector,css).group(1)))
  for fg,bgs,threshold in [('text',['bg','surface'],4.5),('muted',['bg','surface'],4.5),('accent',['bg','surface','active'],4.5),('border',['bg','surface'],3)]:
   for bg in bgs:
    a,z=sorted([lum(vals[fg]),lum(vals[bg])]); r=(z+.05)/(a+.05); ratios.append(f'{theme} {fg}/{bg}={r:.2f}:1');
    if r<threshold: bad.append(ratios[-1])
 check(not bad,'Low contrast: '+', '.join(bad)+'; all ratios: '+', '.join(ratios)); return '; '.join(ratios)+'; token-only check, rendered contrast still needs review.'

@case(31,'AC-15','performance','Sum deployable source bytes (conservative upper bound if each local file loaded once); inspect asset references.','Total deployable source below 500 KiB, no remote dependencies or autoplay in HTML/CSS.','static')
def size_static():
 total=sum(f.stat().st_size for f in SRCFILES); check(total<=512000,str(total)); check(not any(s.select('[autoplay],script[src^="https:"],link[href^="https:"],img[src^="https:"]') for s in SOUP.values()),'Remote dependency/autoplay'); check(not re.search(r'@import|url\(\s*["\']?(?:https?:|//)',(SRC/'style.css').read_text()),'Remote CSS dependency'); return f'{total} bytes total deployable source; conservative disk-size check, not measured browser transfer.'

@case(32,'AC-12','manual accessibility','Visually inspect both themes at desktop/mobile, long translated text, zoom to 200%, focus visibility and screen-reader labels if available.','Readable layout, no overlap or clipped text; no inaccessible essential control; report actual limitations.','manual')
def visual(): pass

class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass

def now(): return datetime.now().astimezone().isoformat(timespec='seconds')
def load_rows():
 old={r['test_id']:r for r in csv.DictReader(CSV.open(encoding='utf-8',newline=''))} if CSV.exists() else {}
 return {tid:dict(zip(COLS,[tid,ac,cat,steps,expected]+[old.get(tid,{}).get(k,'') for k in COLS[5:]])) for tid,(ac,cat,steps,expected,mode,fn) in sorted(CASES.items())}

def save_rows(rows):
 with CSV.open('w',encoding='utf-8',newline='') as f: w=csv.DictWriter(f,fieldnames=COLS); w.writeheader(); w.writerows(rows.values())

def record(rows,tid,result,actual):
 stamp=datetime.now().date().isoformat(); f=EVID/(tid+'.txt'); f.write_text(f'{tid} | {result}\nTime: {now()}\nSource SHA-256: {SOURCE_HASH}\nExpected: {rows[tid]["expected"]}\nActual: {actual}\n',encoding='utf-8'); rows[tid].update(actual=actual,result=result,date=stamp,evidence=str(f.relative_to(ROOT)),fix='' if result=='PASS' else 'Open; investigate in Session 4'); print(f'{tid} {result}: {actual}',flush=True); save_rows(rows)

def pending(rows,tid,reason):
 print(f'{tid} pending: {reason}',flush=True)
 # Do not convert a blocked execution into FAIL. Preserve prior evidence for same source.

def run_one(rows,tid,fn,*args):
 try: actual=fn(*args); record(rows,tid,'PASS',actual)
 except AssertionError as e: record(rows,tid,'FAIL',str(e))
 except Exception as e:
  # Browser infrastructure faults and code/test exceptions are not verified product defects.
  pending(rows,tid,f'{type(e).__name__}: {str(e).splitlines()[0]}'); return str(e)

def summary(rows):
 counts={x:sum(r['result']==x for r in rows.values()) for x in ('PASS','FAIL','')}; f=EVID/'summary.txt'; f.write_text(f'Last runner invocation: {now()}\nSource SHA-256: {SOURCE_HASH}\nTotal: {len(rows)} | PASS: {counts["PASS"]} | FAIL: {counts["FAIL"]} | Pending: {counts[""]}\n'+''.join(f'{r["test_id"]} {r["result"] or "PENDING"}: {r["actual"]}\n' for r in rows.values()),encoding='utf-8'); print(f'PASS {counts["PASS"]} | FAIL {counts["FAIL"]} | PENDING {counts[""]}')
 report=DOC/'04_testing.md'
 if report.exists():
  text=report.read_text(); marker1='<!-- QA_RESULTS_START -->'; marker2='<!-- QA_RESULTS_END -->'
  if marker1 in text and marker2 in text:
   block=f'Last runner invocation: {now()}. Source SHA-256: `{SOURCE_HASH}`.\n\n**{len(rows)} total; {counts["PASS"]} PASS; {counts["FAIL"]} FAIL; {counts[""]} pending.**\n\n| Test | AC | Result | Evidence |\n|---|---|---|---|\n'+''.join(f'| {r["test_id"]} | {r["ac_id"] or "—"} | {r["result"] or "Pending"} | {r["evidence"] or "—"} |\n' for r in rows.values())
   report.write_text(text.split(marker1,1)[0]+marker1+'\n'+block+marker2+text.split(marker2,1)[1],encoding='utf-8')

def main():
 ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(); g.add_argument('--static',action='store_true'); g.add_argument('--browser',action='store_true'); g.add_argument('--public',metavar='HTTPS_URL'); g.add_argument('--record',choices=[k for k,v in CASES.items() if v[4]=='manual']); ap.add_argument('--result',choices=['PASS','FAIL']); ap.add_argument('--actual'); ap.add_argument('--chromium-executable'); ap.add_argument('--only',nargs='+',choices=sorted(CASES)); a=ap.parse_args(); EVID.mkdir(parents=True,exist_ok=True); rows=load_rows(); save_rows(rows)
 # Prevent stale PASS after source changes. Keep old evidence logs, but clear outdated CSV rows.
 for tid,r in rows.items():
  if r['result'] and (not (EVID/(tid+'.txt')).exists() or f'Source SHA-256: {SOURCE_HASH}\n' not in (EVID/(tid+'.txt')).read_text()): r.update(actual='',result='',date='',evidence='',fix='')
 save_rows(rows)
 if a.record:
  if not a.result or not a.actual: ap.error('--record requires --result and --actual (only genuine observations)')
  record(rows,a.record,a.result,'Manual observation reported by operator: '+a.actual); summary(rows); return
 selected=set(a.only or CASES)
 if not (a.browser or a.public):
  for tid in sorted(selected):
   if CASES[tid][4]=='static': run_one(rows,tid,CASES[tid][5])
 if a.static: summary(rows); return
 from playwright.sync_api import sync_playwright
 server=None
 if a.public:
  base=a.public.rstrip('/')+'/'
 else:
  server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(SRC))); threading.Thread(target=server.serve_forever,daemon=True).start(); base=f'http://127.0.0.1:{server.server_port}/'
 issues=[]
 try:
  with sync_playwright() as pw:
   engines=['chromium'] if a.public else ['chromium','firefox']; comp=[]; comp_failed=False
   for engine in engines:
    browser=None
    try:
     opts={'executable_path':a.chromium_executable} if engine=='chromium' and a.chromium_executable else {}
     browser=getattr(pw,engine).launch(**opts)
     with browser.new_context() as c: open_page(c.new_page(),base,'index.html')
    except Exception as e:
     msg=f'{engine} preflight blocked: {str(e).splitlines()[0]}'; issues.append(msg); print(msg,flush=True)
     if browser: browser.close()
     continue
    try:
     print(f'{engine} {browser.version} preflight successful',flush=True)
     for tid in sorted(selected):
      mode=CASES[tid][4]
      if (a.public and mode=='public') or (not a.public and mode=='browser' and engine=='chromium'):
       err=run_one(rows,tid,CASES[tid][5],browser,base)
       if err: issues.append(tid+': '+err.splitlines()[0])
     if not a.public and 'T-15' in selected:
      try: comp.append(engine+' '+browser.version+': '+compatibility(browser,base))
      except AssertionError as e: record(rows,'T-15','FAIL',engine+': '+str(e)); comp_failed=True
      except Exception as e: issues.append(engine+' compatibility blocked: '+str(e).splitlines()[0])
    finally: browser.close()
   if len(comp)==2 and not comp_failed: record(rows,'T-15','PASS','; '.join(comp))
 finally:
  if server: server.shutdown(); server.server_close()
 if issues: (EVID/'runner-limitations.txt').write_text(f'{now()}\n'+'\n'.join(issues)+'\n',encoding='utf-8')
 summary(rows)

if __name__=='__main__': main()

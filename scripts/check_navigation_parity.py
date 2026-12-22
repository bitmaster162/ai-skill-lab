#!/usr/bin/env python3
import phuket_release_profile as u1
from pathlib import Path
import re,sys,json
ROOT=Path(__file__).resolve().parents[1];LIVE=ROOT/'deploy/live';README=ROOT/'README.md';errors=[];checks=0
release=json.loads((LIVE/'_release.json').read_text(encoding='utf-8')).get('release_id')
from seo_method_static_release_profile_r1 import inherited_gate_family
release=inherited_gate_family(release)
E32=release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}
WORKSHOP={'index.html': ('/start', '/en', False), 'en.html': ('/en/start', '/', True), 'start.html': ('/start', '/en/start', False), 'en/start.html': ('/en/start', '/start', True), 'pricing.html': ('/start', '/en/pricing', False), 'en/pricing.html': ('/en/start', '/pricing', True), 'family.html': ('/start', '/en/family', False), 'en/family.html': ('/en/start', '/family', True), 'personal.html': ('/start', '/en/personal', False), 'teens.html': ('/start', '/en/teens', False), 'kids.html': ('/start', '/en/kids', False), 'business.html': ('/start', '/en/business', False), 'faq.html': ('/start', '/en/faq', False), 'en/personal.html': ('/en/start', '/personal', True), 'en/teens.html': ('/en/start', '/teens', True), 'en/kids.html': ('/en/start', '/kids', True), 'en/business.html': ('/en/start', '/business', True), 'en/faq.html': ('/en/start', '/faq', True),'parents.html': ('/start', '/en/parents', False),'curriculum.html': ('/start', '/en/curriculum', False),'phuket.html': ('/start', '/en/phuket', False),'studio.html': ('/start', '/en/studio', False),'build.html': ('/start', '/en/build', False),'matcher.html': ('/start', '/en/matcher', False),'challenge.html': ('/start', '/en/challenge', False),'proof.html': ('/start', '/en/proof', False),'projects.html': ('/start', '/en/projects', False),'en/parents.html': ('/en/start', '/parents', True),'en/curriculum.html': ('/en/start', '/curriculum', True),'en/phuket.html': ('/en/start', '/phuket', True),'en/studio.html': ('/en/start', '/studio', True),'en/build.html': ('/en/start', '/build', True),'en/matcher.html': ('/en/start', '/matcher', True),'en/challenge.html': ('/en/start', '/challenge', True),'en/proof.html': ('/en/start', '/proof', True),'en/projects.html': ('/en/start', '/projects', True),'about.html':('/start','/en/about',False),'certificate.html':('/start','/en/certificate',False),'method.html':('/start','/en/method',False),'safety.html':('/start','/en/safety',False),'privacy.html':('/start','/en/privacy',False),'terms.html':('/start','/en/terms',False),'en/about.html':('/en/start','/about',True),'en/certificate.html':('/en/start','/certificate',True),'en/method.html':('/en/start','/method',True),'en/safety.html':('/en/start','/safety',True),'en/privacy.html':('/en/start','/privacy',True),'en/terms.html':('/en/start','/terms',True),'guides.html':('/start','/en/guides',False),'en/guides.html':('/en/start','/guides',True),'guides/ai-safety-for-kids.html':('/start','/en/guides/ai-safety-for-kids',False),'en/guides/ai-safety-for-kids.html':('/en/start','/guides/ai-safety-for-kids',True)}
if release in ('T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'):
 WORKSHOP['guides/ai-first-tasks-for-adults.html']=('/start','/en/guides/ai-first-tasks-for-adults',False)
 WORKSHOP['en/guides/ai-first-tasks-for-adults.html']=('/en/start','/guides/ai-first-tasks-for-adults',True)
from guide_route_admission import restored_guide_routes, r711_routes
for route in restored_guide_routes() | r711_routes():
 en = route.startswith("/en/")
 alternate = route[3:] if en else "/en" + route
 WORKSHOP[route[1:] + ".html"] = ("/en/start" if en else "/start", alternate, en)
public=set();legacy=0;sitemap=(LIVE/'sitemap.xml').read_text(encoding='utf-8')
for p in sorted(LIVE.rglob('*.html')):
 if p.name=='404.html':continue
 rel=p.relative_to(LIVE).as_posix();route='/' if rel=='index.html' else '/en' if rel=='en.html' else '/'+rel[:-5];public.add(route);text=p.read_text(encoding='utf-8')
 if u1.universe_page(p): continue
 if rel in WORKSHOP:
  start,alternate,en=WORKSHOP[rel];checks+=1
  m=re.search(r'<header class="workshopHeader">(.*?)</header>',text,re.S)
  if not m:errors.append(f'{rel}: workshop header missing');continue
  h=m.group(1);expected=[f'/en{x}' for x in ['/personal','/teens','/kids','/business','/studio','/pricing']] if en else ['/personal','/teens','/kids','/business','/studio','/pricing']
  for href in expected:
   checks+=1
   if h.count(f'href="{href}"')!=1:errors.append(f'{rel}: workshop menu {href} count drift')
  expected_lab_aria='aria-label="Инструменты"' if E32 and not en else 'aria-label="Proof Lab"'
  for marker in ['data-lab-command-open',expected_lab_aria,f'href="{alternate}"',f'href="{start}"']:
   checks+=1
   if marker not in h:errors.append(f'{rel}: missing {marker}')
  lab_label='LAB — open Lab Command (Ctrl K)' if en else ('Открыть инструменты' if E32 else 'LAB — открыть Lab Command (Ctrl K)')
  checks+=1
  if f'aria-label="{lab_label}"' not in h: errors.append(f'{rel}: LAB label-in-name drift')
  if E32 and not en:
   checks+=2
   if '<a class="workshopUtility" href="/proof" aria-label="Инструменты">Инструменты</a>' not in h:errors.append(f'{rel}: RU instruments label/route mismatch')
   if not re.search(r'<button class="workshopUtility" hidden[^>]*data-lab-command-open[^>]*aria-label="Открыть инструменты"',h):errors.append(f'{rel}: RU visible Ctrl K trigger not hidden')
  if '<header class="nav">' in text:errors.append(f'{rel}: legacy header returned')
  f=re.search(r'<footer class="workshopFooter">(.*?)</footer>',text,re.S);checks+=1
  if not f: errors.append(f'{rel}: workshop footer missing')
  else:
   footer=f.group(1)
   targets=[('/en/method','Method'),('/en/curriculum','Curriculum'),('/en/phuket','Phuket')] if en else [('/method','Метод'),('/curriculum','Программа'),('/phuket','Пхукет')]
   for href,label in targets:
    checks+=2
    if footer.count(f'href="{href}"')!=1: errors.append(f'{rel}: footer {href} count drift')
    if f'>{label}</a>' not in footer: errors.append(f'{rel}: footer label {label} missing')
  if rel in {'index.html','en.html'}:
   prefix='/en' if en else ''
   key_targets=[prefix+x for x in ['/pricing','/start','/kids','/teens','/parents','/personal','/business','/phuket','/faq']]
   for href in key_targets:
    checks+=2
    if text.count(f'href="{href}"')<1: errors.append(f'{rel}: home key link {href} missing')
    if not f or f.group(1).count(f'href="{href}"')<1: errors.append(f'{rel}: footer key link {href} missing')
    key_rel=href.lstrip('/')+'.html'
    key_text=(LIVE/key_rel).read_text(encoding='utf-8')
    canonical=f'https://aiskillab.work{href}'
    checks+=2
    if f'<link rel="canonical" href="{canonical}">' not in key_text: errors.append(f'{key_rel}: self-canonical missing')
    if f'<loc>{canonical}</loc>' not in sitemap: errors.append(f'{key_rel}: sitemap entry missing')
 else:
  legacy+=1;en=rel.startswith('en/');expected=[f'/en{x}' for x in ['/personal','/business','/kids','/teens','/pricing','/about','/faq']] if en else ['/personal','/business','/kids','/teens','/pricing','/about','/faq']
  m=re.search(r'<header class="nav">(.*?)</header>',text,re.S);checks+=1
  if not m:errors.append(f'{rel}: legacy nav missing');continue
  h=m.group(1)
  for href in expected:
   checks+=1
   if h.count(f'href="{href}"')!=2:errors.append(f'{rel}: legacy menu {href} count drift')
source=(ROOT/'components/workshop/WorkshopShell.tsx').read_text(encoding='utf-8')
home_source=(ROOT/'components/workshop/WorkshopHome.tsx').read_text(encoding='utf-8')
checks+=2
if 'href={p("/parents")}' not in home_source: errors.append('WorkshopHome missing Parents key link')
if '/parents' not in source or '/en/parents' not in source: errors.append('WorkshopShell footer missing Parents key links')
for label in ['Взрослые','Подростки','Дети','Бизнес',('Студия' if E32 else 'Studio'),'Цены','Adults','Teens','Kids','Business','Pricing']:
 checks+=1
 if label not in source:errors.append(f'WorkshopShell missing {label}')
for forbidden in ['Взрослым','Стоимость','Дети 8–13','Подростки 14–18']:
 checks+=1
 if f'[["{forbidden}"' in source:errors.append(f'Workshop menu stale label {forbidden}')
lab_source=(ROOT/'components/LabCommand.tsx').read_text(encoding='utf-8')
for marker in [('Открыть инструменты' if E32 else 'LAB — открыть Lab Command (Ctrl K)'),'LAB — open Lab Command (Ctrl K)']:
 checks+=1
 if marker not in lab_source:errors.append(f'LabCommand source label missing {marker}')
for rel,expected_h2 in [('method.html',5),('en/method.html',5),('phuket.html',3),('en/phuket.html',3)]:
 t=(LIVE/rel).read_text(encoding='utf-8'); checks+=2
 if '<h3' in t: errors.append(f'{rel}: h3 remains after h1')
 if t.count('<h2') < expected_h2: errors.append(f'{rel}: h2 count {t.count("<h2")} < {expected_h2}')
for rel in ['app/(ru)/method/page.tsx','app/(en)/en/method/page.tsx','app/(ru)/phuket/page.tsx','app/(en)/en/phuket/page.tsx']:
 t=(ROOT/rel).read_text(encoding='utf-8'); checks+=2
 if '<h3' in t: errors.append(f'{rel}: source h3 remains')
 if '<h2' not in t: errors.append(f'{rel}: source h2 missing')
for marker in ['/method','/curriculum','/phuket','/en/method','/en/curriculum','/en/phuket','Метод','Программа','Пхукет','Method','Curriculum','Phuket']:
 checks+=1
 if marker not in source:errors.append(f'WorkshopShell footer discovery missing {marker}')
incoming_targets=['/curriculum','/en/curriculum','/phuket','/en/phuket','/method','/en/method']
incoming={target:set() for target in incoming_targets}
for p in sorted(LIVE.rglob('*.html')):
 if p.name=='404.html': continue
 rel=p.relative_to(LIVE).as_posix(); route='/' if rel=='index.html' else '/en' if rel=='en.html' else '/'+rel[:-5]
 text=p.read_text(encoding='utf-8')
 for href in re.findall(r'href="([^"]+)"',text):
  path=href.split('#',1)[0]
  if path in incoming and route!=path: incoming[path].add(route)
for target in incoming_targets:
 checks+=1
 if len(incoming[target])<10: errors.append(f'inlinks {target}={len(incoming[target])}, expected >=10')
readme=README.read_text(encoding='utf-8')
for label,expected in [('RU',{r for r in public if r=='/' or not r.startswith('/en')}),('EN',{r for r in public if r=='/en' or r.startswith('/en/')})]:
 m=re.search(rf'^- {label}: (.+)$',readme,re.M);checks+=1
 if not m:errors.append(f'README missing {label} inventory')
 elif set(re.findall(r'`([^`]+)`',m.group(1)))!=expected:errors.append(f'README {label} inventory drift')
print(f'navigation_parity_checks={checks} workshop_pages={len(WORKSHOP)} legacy_pages={legacy}')
if errors:
 for e in errors:print('FAIL:',e)
 sys.exit(1)
print('NAVIGATION_PARITY_PASS')

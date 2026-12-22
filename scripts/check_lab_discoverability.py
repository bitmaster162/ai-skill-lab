#!/usr/bin/env python3
import phuket_release_profile as u1
from pathlib import Path
import re,sys,json
ROOT=Path(__file__).resolve().parents[1];LIVE=ROOT/'deploy/live';errors=[];checks=0
WORKSHOP={'business.html','en.html','en/business.html','en/family.html','en/faq.html','en/kids.html','en/personal.html','en/pricing.html','en/start.html','en/teens.html','family.html','faq.html','index.html','kids.html','personal.html','pricing.html','start.html','teens.html','parents.html','curriculum.html','phuket.html','studio.html','build.html','matcher.html','challenge.html','proof.html','projects.html','en/parents.html','en/curriculum.html','en/phuket.html','en/studio.html','en/build.html','en/matcher.html','en/challenge.html','en/proof.html','en/projects.html','about.html','certificate.html','en/certificate.html','method.html','safety.html','privacy.html','terms.html','en/about.html','en/method.html','en/safety.html','en/privacy.html','en/terms.html'};WORKSHOP|={'guides.html','en/guides.html','guides/ai-safety-for-kids.html','en/guides/ai-safety-for-kids.html'};legacy=0
release=json.loads((LIVE/'_release.json').read_text(encoding='utf8')).get('release_id')
from seo_method_static_release_profile_r1 import inherited_gate_family
release=inherited_gate_family(release)
e32=release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}
if release in ('T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'):
 from guide_route_admission import require_public_html
 WORKSHOP|={'guides/ai-first-tasks-for-adults.html','en/guides/ai-first-tasks-for-adults.html'}
 require_public_html(LIVE)
 from guide_route_admission import restored_guide_routes, r711_routes
 WORKSHOP.update(route.lstrip('/') + '.html' for route in (restored_guide_routes() | r711_routes()))
for p in sorted(LIVE.rglob('*.html')):
 if p.name=='404.html':continue
 rel=p.relative_to(LIVE).as_posix();text=p.read_text(encoding='utf-8');en=rel=='en.html' or rel.startswith('en/');expect='/en/proof' if en else '/proof'
 if u1.universe_page(p): continue
 if rel in WORKSHOP:
  checks+=5
  if '<header class="workshopHeader">' not in text:errors.append(f'{rel}: workshop header missing')
  label='aria-label="Инструменты"' if e32 and not en else 'aria-label="Proof Lab"'
  if text.count(label)!=1:errors.append(f'{rel}: LAB action count')
  if f'href="{expect}"' not in text:errors.append(f'{rel}: proof route missing')
  if text.count('data-lab-command-open')!=1:errors.append(f'{rel}: command opener count')
  if text.count('aria-keyshortcuts="Control+K Meta+K"')!=1:errors.append(f'{rel}: shortcut count')
 else:
  legacy+=1;m=re.search(r'<header class="nav">(.*?)</header>',text,re.S);checks+=1
  if not m:errors.append(f'{rel}: legacy nav missing');continue
  h=m.group(1);checks+=2
  if h.count('aria-label="Proof Lab">LAB</a>')!=1:errors.append(f'{rel}: legacy LAB count')
  if h.count(f'href="{expect}"')<1:errors.append(f'{rel}: legacy proof href')
shell=(ROOT/'components/workshop/WorkshopShell.tsx').read_text(encoding='utf-8')
for marker in ([ 'aria-label={en ? "Proof Lab" : "Инструменты"}', '<LabCommand locale={locale} />'] if e32 else ['aria-label="Proof Lab">LAB','<LabCommand locale={locale} />']):
 checks+=1
 if marker not in shell:errors.append(f'WorkshopShell missing {marker}')
print(f'lab_discoverability_checks={checks} workshop_pages={len(WORKSHOP)} legacy_pages={legacy}')
if errors:
 for e in errors:print('FAIL:',e)
 sys.exit(1)
print('LAB_DISCOVERABILITY_PASS')

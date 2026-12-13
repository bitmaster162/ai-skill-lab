#!/usr/bin/env python3
from __future__ import annotations
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import json, re, sys

ROOT=Path(__file__).resolve().parents[1]
LIVE=ROOT/'deploy'/'live'

release=json.loads((LIVE/'_release.json').read_text(encoding='utf-8')).get('release_id')
from seo_method_static_release_profile_r1 import inherited_gate_family
from guide_route_admission import LT10_RELEASE_ID
lt10 = release == LT10_RELEASE_ID
release = 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015' if lt10 else inherited_gate_family(release)
MAX_NON_FONT_TOTAL=(1120 if release == 'T1_6F2_ADULT_FIRST_TASKS_R1' else 1060 if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1'} else 1040 if release in {'N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1'} else 1016 if release=='A9_REAL_PROJECTS_R1' else 1006 if release=='A8_PROMPT_AUDITOR_R1' else 998 if release=='A7_SAFETY_QUIZ_R1' else 995 if release=='OG20_R1' else 815 if release in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1'} else 800 if release in {'N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1'} else 760 if release=='E2_GUIDES_R1' else 701 if release=='R160_F1_2_PRIVACY_DISCLOSURE' else 699 if release=='R158_F1_2_MATCHER_V2' else 695 if release=='R157_I1_3_INDEXABILITY' else 683 if release in {'R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW'} else 669 if release=='R154_E1_5_METADATA' else 621 if release=='R153_E1_4_INTRO_CALL' else 599 if release in {'R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY'} else 596 if release in {'R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT'} else 556 if release in {'R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND'} else 536 if release=='R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH' else 526)*1024  # R155 measured +14,237 B vs R154; 683 KiB leaves 504 B headroom.
MAX_FONT_TOTAL=84*1024
MAX_FONT_FILE=54*1024
MAX_HTML=(36 if release in {'N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'} else 29 if release=='E2_GUIDES_R1' else 28 if release in {'R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 26 if release=='R153_E1_4_INTRO_CALL' else 25 if release in {'R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY'} else 24)*1024  # R155 largest page business.html=28,397 B; 28 KiB leaves 275 B headroom.
MAX_CSS=(41 if release in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'} else 39 if release in {'A4_PHUKET_LOCAL_R1','A3_CALCOM_R1'} else 38 if release=='N15_AGENT_SAFETY_R1' else 36)*1024
MAX_IMAGE=128*1024
MAX_INLINE_JS=24*1024
if release in ('PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'):
    from phuket_release_profile import verify_integrity, profile
    if lt10:
        from lt10_performance import sha, verify
        profile_raw = (ROOT / "data/phuket_universe_u3_e38_r7b_profile.json").read_bytes()
        if sha(profile_raw) != "4bb0b241618a3d75aee2de39ffd1771279e4d13399e00af2fa45661e57b26d39":
            raise ValueError("LT10_PERFORMANCE_DENY profile digest")
        budgets = json.loads(profile_raw)["budgets"]
        MAX_NON_FONT_TOTAL = verify(ROOT)
    else:
        verify_integrity()
        budgets = profile()["budgets"]
        MAX_NON_FONT_TOTAL = budgets["nonfont_max_bytes"]
    MAX_FONT_TOTAL = 121388
    if release in {"PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015", "PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015"}:
        MAX_HTML = budgets["html_max_file_bytes"]
        MAX_CSS = budgets["css_max_file_bytes"]
        MAX_FONT_FILE = budgets["font_max_file_bytes"]
IMPORT_RE=re.compile(r'@import\s+(?:url\()?["\']?([^"\')\s;]+)', re.I)

class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.subresources=[]; self.stylesheets=0; self.in_script=False; self.script_external=False; self.buf=[]; self.inline_scripts=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='link':
            rel=set((a.get('rel') or '').lower().split())
            href=a.get('href','')
            if 'stylesheet' in rel:
                self.stylesheets+=1; self.subresources.append(('stylesheet',href))
            elif rel & {'icon','manifest','preload','modulepreload'}:
                self.subresources.append(('/'.join(sorted(rel)),href))
        elif tag in {'img','source','video','audio','iframe'}:
            src=a.get('src') or a.get('srcset') or ''
            if src:self.subresources.append((tag,src))
        elif tag=='script':
            src=a.get('src','')
            if src:self.subresources.append(('script',src));self.script_external=True
            else:self.in_script=True;self.script_external=False;self.buf=[]
    def handle_data(self,data):
        if self.in_script:self.buf.append(data)
    def handle_endtag(self,tag):
        if tag=='script' and self.in_script:
            self.inline_scripts.append(''.join(self.buf));self.in_script=False;self.buf=[]

def external(url:str)->bool:
    u=urlparse(url)
    return bool(u.scheme or u.netloc) and not url.startswith('data:')

errors=[]; checks=0
files=[p for p in LIVE.rglob('*') if p.is_file() and p.name!='_release.json']
font_files=[p for p in files if p.suffix.lower()=='.woff2']
font_total=sum(p.stat().st_size for p in font_files)
non_font_total=sum(p.stat().st_size for p in files if p not in font_files)
total=font_total+non_font_total
# Exact SITE-A1/A2 successor only. Historical R7B/R31 limits above remain unchanged.
if not lt10 and release == 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015':
    import site_a1_a2_r2_successor as site_a2
    if site_a2.active():
        from site_a2_exact_performance import verify_live
        MAX_NON_FONT_TOTAL = verify_live(ROOT, non_font_total)
checks+=1
if non_font_total>MAX_NON_FONT_TOTAL:errors.append(f'non-font payload {non_font_total} > {MAX_NON_FONT_TOTAL}')
checks+=1
if font_total>MAX_FONT_TOTAL:errors.append(f'font payload {font_total} > {MAX_FONT_TOTAL}')
checks+=1
if len(font_files)!=(4 if release in ('PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015') else 2):errors.append(f'woff2 files {len(font_files)} != 2')
for font in font_files:
    checks+=1
    if font.stat().st_size>MAX_FONT_FILE:errors.append(f'{font.relative_to(LIVE)} {font.stat().st_size} > {MAX_FONT_FILE}')

css_files=sorted(LIVE.rglob('*.css'))
for css in css_files:
    rel=css.relative_to(LIVE).as_posix(); checks+=1
    if css.stat().st_size>MAX_CSS:errors.append(f'{rel} {css.stat().st_size} > {MAX_CSS}')
    text=css.read_text(encoding='utf-8')
    for raw in IMPORT_RE.findall(text):
        checks+=1
        if external(raw):
            errors.append(f'{rel}: external CSS import {raw}')
            continue
        target=(LIVE/raw.split('?',1)[0].split('#',1)[0].lstrip('/')).resolve()
        live=LIVE.resolve()
        if target!=live and live not in target.parents:
            errors.append(f'{rel}: CSS import escapes live root {raw}')
        elif not target.is_file():
            errors.append(f'{rel}: missing CSS import {raw}')

for p in sorted(LIVE.rglob('*.html')):
    rel=p.relative_to(LIVE).as_posix(); size=p.stat().st_size; checks+=1
    if size>MAX_HTML:errors.append(f'{rel}: HTML {size} > {MAX_HTML}')
    a=Audit();a.feed(p.read_text(encoding='utf-8'))
    checks+=1
    u2_page = release in {'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} and rel in {'phuket-universe.html', 'en/phuket-universe.html'}
    expected_stylesheets = 2 if u2_page else 1
    if a.stylesheets != expected_stylesheets:errors.append(f'{rel}: expected {expected_stylesheets} stylesheets, got {a.stylesheets}')
    if u2_page and [url for kind, url in a.subresources if kind == 'stylesheet'] != ['/phuket-universe.css', '/phuket-housing-u2.css']:
        errors.append(f'{rel}: R6 exact stylesheet set/order drift')
    inline_bytes=sum(len(x.encode('utf-8')) for x in a.inline_scripts); checks+=1
    if inline_bytes>MAX_INLINE_JS:errors.append(f'{rel}: inline script bytes {inline_bytes} > {MAX_INLINE_JS}')
    for kind,url in a.subresources:
        checks+=1
        if external(url):errors.append(f'{rel}: external {kind} subresource {url}')

for p in sorted(LIVE.rglob('*')):
    if p.is_file() and p.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.gif','.avif'}:
        checks+=1
        if p.stat().st_size>MAX_IMAGE:errors.append(f'{p.relative_to(LIVE)}: image {p.stat().st_size} > {MAX_IMAGE}')

print(f'performance_checks={checks} total_bytes={total} non_font_bytes={non_font_total} font_bytes={font_total} css_files={len(css_files)} files={len(files)}')
if errors:
    print('STATIC_PERFORMANCE_FAIL');[print('-',e) for e in errors];sys.exit(1)
print('STATIC_PERFORMANCE_PASS')

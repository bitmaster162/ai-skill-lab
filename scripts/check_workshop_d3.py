#!/usr/bin/env python3
"""R98: source/static audience, business and FAQ release contracts."""
import phuket_release_profile as u1
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, urlsplit
import json
import re
import sys
from public_origin import PUBLIC_ORIGIN
ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / 'deploy/live'
E32=json.loads((LIVE/'_release.json').read_text(encoding='utf8')).get('release_id') in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}
errors = []
checks = 0
CONTACT_URLS = ['https://t.me/BiTFormer','https://wa.me/66649701204','https://line.me/ti/p/~iwf555','mailto:robert@aiskillab.work']

def source_path(rel):
 grouped=(ROOT/'app'/'(ru)'/'layout.tsx').exists() and (ROOT/'app'/'(en)'/'layout.tsx').exists()
 if not grouped or not rel.startswith('app/') or not rel.endswith('page.tsx'):return ROOT/rel
 if rel.startswith('app/en/'):return ROOT/('app/(en)/en/'+rel.removeprefix('app/en/'))
 return ROOT/('app/(ru)/'+rel.removeprefix('app/'))

def require(condition, message):
    global checks
    checks += 1
    if not condition:
        errors.append(message)

def read(path):
    return source_path(path).read_text(encoding='utf-8')

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []; self.ids = []; self.text = []; self.inputs = []
        self.h1 = 0; self.forms = 0; self.details = 0; self.skip = 0
        self.canonical = []; self.alternates = {}; self.styles = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'): self.skip += 1
        if a.get('id'): self.ids.append(a['id'])
        if tag == 'a': self.hrefs.append(a.get('href', ''))
        if tag == 'input': self.inputs.append(a)
        if tag == 'h1': self.h1 += 1
        if tag == 'form': self.forms += 1
        if tag == 'details': self.details += 1
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a.get('href'))
        if tag == 'link' and a.get('rel') == 'alternate': self.alternates[a.get('hreflang')] = a.get('href')
        if tag == 'link' and a.get('rel') == 'stylesheet': self.styles.append(a.get('href'))
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
    def handle_data(self, data):
        if not self.skip: self.text.append(data)

facts = json.loads(read('data/commercial_facts.json'))
release_id = json.loads(read('deploy/live/_release.json')).get('release_id')
from seo_method_static_release_profile_r1 import inherited_gate_family
from guide_route_admission import LT10_RELEASE_ID
lt10 = release_id == LT10_RELEASE_ID
if lt10:
    from lt10_performance import verify
    verify(ROOT)  # Admit the inherited checks only for the proven live snapshot.
    release_id = 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'
    E32 = True
else:
    release_id = inherited_gate_family(release_id)
from seo_method_static_release_profile_r1 import lineage_active as seo_method_active
if seo_method_active():E32=True
N15_RESEARCH_URLS = ['https://replit.com/blog/doubling-down-on-our-commitment-to-secure-vibe-coding','https://www.scworld.com/news/microsoft-365-copilot-zero-click-vulnerability-enabled-data-exfiltration','https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/']
source = read('components/workshop/WorkshopAudience.tsx')
match = re.search(r'const programs = (.*?) as const;', source, re.S)
require(bool(match), 'Audience program authority missing')
programs = json.loads(match[1]) if match else {}
require(set(programs) == {'adult', 'teens', 'kids'}, 'Audience track set')
for track, count in [('adult', 5), ('teens', 10), ('kids', 10)]:
    for locale in ('ru', 'en'):
        require(len(programs.get(track, {}).get(locale, [])) == count, f'{track}/{locale} curriculum count')
for token in ('commercialFacts.tracks[audience]', 'sessionDurationMinutes', 'plans.map', 'href={p("/start")}', 'href={p("/safety")}', 'href={p("/parents")}', 'href={p("/family")}'):
    require(token in source, f'Audience contract: {token}')
origin = PUBLIC_ORIGIN
for locale, prefix in [('ru', ''), ('en', 'en/')]:
    for route in ('personal', 'teens', 'kids', 'business', 'faq'):
        rel = f'deploy/live/{prefix}{route}.html'
        html = read(rel); page = Page(); page.feed(html)
        visible = ' '.join(' '.join(page.text).split())
        mount = read(f'app/{prefix}{route}/page.tsx')
        component = 'WorkshopBusiness' if route == 'business' else 'WorkshopFaq' if route == 'faq' else 'WorkshopAudience'
        require(f'<{component} ' in mount and f'locale="{locale}"' in mount, f'{rel}: source mount')
        require(page.h1 == 1 and page.forms == 0, f'{rel}: heading/form boundary')
        require('main' in page.ids and len(page.ids) == len(set(page.ids)), f'{rel}: unique IDs')
        require(page.styles == ['/workshop.css'], f'{rel}: shared CSS')
        require(page.canonical == [origin + '/' + prefix + route], f'{rel}: canonical')
        require(page.alternates == {'ru': origin+'/'+route, 'en': origin+'/en/'+route, 'x-default': origin+'/'+route}, f'{rel}: alternates')
        external = [h for h in page.hrefs if urlsplit(h).scheme or h.startswith('//')]
        if route in ('personal','teens','kids','business'):
            intro_text = "Здравствуйте! Хочу записаться на бесплатный звонок-знакомство, 15 минут." if locale == 'ru' else "Hi! I'd like to book the free 15-minute intro call."
            expected_external = ['https://wa.me/66649701204?text='+quote(intro_text,safe=''), 'https://t.me/BiTFormer'] + (N15_RESEARCH_URLS if release_id in {'N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} and route in ('personal','teens','business') else []) + CONTACT_URLS
        else:
            expected_external = CONTACT_URLS
        require(external == expected_external, f'{rel}: approved contact anchors {external}')
        start = '/' + prefix + 'start' + ('#business-brief' if route == 'business' else '')
        require(start in page.hrefs, f'{rel}: Start route')
        require('<header class="workshopHeader">' in html and html.count('data-lab-command-open') == 1, f'{rel}: Workshop navigation')
        for marker in ('fonts.googleapis.com','fonts.gstatic.com','support.js','x-dc','sc-for','sc-if','href="#"','[response time]'):
            require(marker not in html, f'{rel}: forbidden {marker}')
        if route in ('personal','teens','kids'):
            track = 'adult' if route == 'personal' else route
            require(f'audience="{track}"' in mount, f'{rel}: exact audience')
            for plan in facts['tracks'][track]:
                require(all(str(plan[k]) in visible for k in ('name','price',f'sessions_{locale}')), f'{rel}: {plan["name"]} facts')
            require(('60 минут' if locale == 'ru' else '60 minutes') in visible, f'{rel}: duration')
            for _, title, body in programs.get(track, {}).get(locale, []):
                require(title in visible and body in visible, f'{rel}: curriculum {title}')
        if route in ('kids','teens'):
            require('/'+prefix+'safety' in page.hrefs and '/'+prefix+'parents' in page.hrefs, f'{rel}: safety/parents')
            require(('организационный контакт' if locale == 'ru' else 'organizational contact') in visible.lower(), f'{rel}: adult contact')
            require(('младше 13' if locale == 'ru' else 'under 13') in visible if route == 'kids' else ('13–17' in visible), f'{rel}: age boundary')
        if route == 'faq':
            require(page.details == 11, f'{rel}: 11 disclosures')
            question = 'Что происходит после первого сообщения?' if locale == 'ru' else 'What happens after my first message?'
            require(question in visible, f'{rel}: neutral contact question')
        if route == 'business':
            require('data-pilot-simulator' in html and html.count('data-pilot-key=') == 4, f'{rel}: simulator')
            require('data-business-value' in html and html.count('id="r98-business-calculator"') == 1, f'{rel}: calculator runtime')
            calculator_inputs = [i for i in page.inputs if (i.get('id') or '').startswith('bv-')]
            require({i.get('id') for i in calculator_inputs} == {'bv-team','bv-hours','bv-rate','bv-recoverable'}, f'{rel}: four calculator inputs')
            require(all('disabled' in i for i in calculator_inputs) and '<noscript>' in html, f'{rel}: no-JS boundary')
            semantic=('Выпустить','Доработать','Остановить') if E32 and locale=='ru' else ('Ship','Revise','Stop')
            for value in ('$890','$390','$1,560','$4,900','$490','$890','35',*semantic):
                require(value in visible, f'{rel}: business authority {value}')
            require('сценарий' in visible.lower() if locale == 'ru' else 'scenario' in visible.lower(), f'{rel}: sensitivity disclaimer')

for file in ('WorkshopAudience.tsx','WorkshopBusiness.tsx','WorkshopFaq.tsx'):
    text = read('components/workshop/'+file)
    require('<WorkshopShell ' in text, f'{file}: shared shell')
    for marker in ('t.me/','wa.me/','line.me/','mailto:','tel:','<form','[response time]'):
        require(marker not in text, f'{file}: forbidden {marker}')
calc = read('components/BusinessValueCalculator.tsx')
require('href={startHref}' in calc and '/start#business-brief' in calc and 't.me/' not in calc, 'Calculator internal CTA')
require('data-bv-brief' in calc and 'useSyncExternalStore' in calc, 'Calculator brief/hydration')
all_pages = list(LIVE.rglob('*.html'))
from guide_route_admission import admitted_route_count
require(len(all_pages) == admitted_route_count() + 1, 'approved HTML files including 404')
manifest = json.loads(read('deploy/live/_release.json'))
expected_files=116 if lt10 else u1.profile()["file_count"] if u1.active() else 98 if manifest.get('release_id')=='T1_6F2_ADULT_FIRST_TASKS_R1' else 96 if manifest.get('release_id') in {'N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} else 94 if manifest.get('release_id') in {'A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1'} else 93 if manifest.get('release_id')=='A7_SAFETY_QUIZ_R1' else 92 if manifest.get('release_id')=='OG20_R1' else 72 if manifest.get('release_id') in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1'} else 71 if manifest.get('release_id') in {'E2_GUIDES_R1','N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1'} else 67 if manifest.get('release_id') in {'R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 66 if manifest.get('release_id') in {'R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY'} else 65 if manifest.get('release_id') in {'R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY'} else 63 if manifest.get('release_id') in {'R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY'} else 61 if manifest.get('release_id') in {'R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY'} else 59 if manifest.get('release_id') in {'R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD'} else 58; require(manifest.get('file_count') == expected_files, f'{expected_files} release files')
require(manifest.get('schema') == 'ai-skill-lab.static-release.v1', 'Release schema')

def luminance(value):
    channels = [int(value[i:i+2],16)/255 for i in (1,3,5)]
    linear = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in channels]
    return sum(x*w for x,w in zip(linear,(.2126,.7152,.0722)))

css_paths = ('components/workshop/WorkshopShell.module.css','deploy/live/workshop.css')
for color in ('#8ab4ff','#5ee0c0','#c9a3ff','#f5f7f9'):
    contrast = (luminance(color)+.05)/(luminance('#0b0d10')+.05)
    require(contrast >= 4.5, f'Audience contrast {color}')
for rel in css_paths:
    css = read(rel)
    for token in ('.audienceHero{','.lessonGrid{','.audiencePrices{','.faqList', '#8ab4ff','#5ee0c0','#c9a3ff'):
        require(token in css, f'{rel}: {token}')
    for token in ('@import','fonts.googleapis.com','fonts.gstatic.com','box-shadow','translateY(','scale('):
        require(token not in css, f'{rel}: forbidden {token}')
workflow = read('.github/workflows/static-qa.yml')
for command in ('python scripts/check_workshop_d3.py','node scripts/check_business_calculator_runtime.mjs'):
    require(workflow.count(command) == 1, f'Workflow command {command}')

# R98_D3_C1: preserve the bounded static Lab Command readability correction.
lab_dialog_css = '.labDialog :is(p,.proofConsoleTop,.proofConsoleFoot){display:flex;gap:8px;flex-wrap:wrap}.labDialog :is(a,button){padding:13px}\n'
workshop_css = read('deploy/live/workshop.css')
if release_id in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1','A3_CALCOM_R1','A4_PHUKET_LOCAL_R1','N15_AGENT_SAFETY_R1','E2_GUIDES_R1','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
    require(lab_dialog_css in workshop_css, 'Lab dialog correction preserved')
else:
    require(workshop_css.endswith(lab_dialog_css), 'Lab dialog correction suffix')
require(workshop_css.count(lab_dialog_css) == 1, 'Lab dialog correction applied once')

print(f'workshop_d3_checks={checks} r98_target_routes=10 public_routes={len(all_pages)-1}')
if errors:
    print('\n'.join('FAIL: '+error for error in errors)); sys.exit(1)
print('WORKSHOP_D3_PASS')

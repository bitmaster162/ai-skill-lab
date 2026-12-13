#!/usr/bin/env python3
import phuket_release_profile as u1
import site_r31_post_r7c_profile as post_r31
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]; LIVE=ROOT/'deploy/live'; errors=[]; checks=0
def source_path(rel):
 grouped=(ROOT/'app'/'(ru)'/'layout.tsx').exists() and (ROOT/'app'/'(en)'/'layout.tsx').exists()
 if not grouped or not rel.startswith('app/') or not rel.endswith('page.tsx'):return ROOT/rel
 if rel.startswith('app/en/'):return ROOT/('app/(en)/en/'+rel.removeprefix('app/en/'))
 return ROOT/('app/(ru)/'+rel.removeprefix('app/'))
def req(c,m):
 global checks; checks+=1
 if not c: errors.append(m)
def read(rel): return source_path(rel).read_text(encoding='utf-8')
import site_a1_a2_r2_successor as site_a2
from guide_route_admission import LT10_RELEASE_ID
from lt10_performance import REDIRECTS
lt10 = json.loads(read('deploy/live/_release.json')).get('release_id') == LT10_RELEASE_ID
if lt10:
 from lt10_performance import verify
 verify(ROOT)
SUCCESSOR=site_a2.active()
POST_R31=lt10 or post_r31.active() or SUCCESSOR
if POST_R31 and not lt10:
 (site_a2.verify() if SUCCESSOR else post_r31.check_release())
source=read('components/workshop/WorkshopStart.tsx')
for marker in ['import { LeadForm } from "@/components/LeadForm";','<LeadForm locale={locale}/>','START · APPLICATION + CONTACT',('НАЧАЛО · ЗАЯВКА + КОНТАКТ' if SUCCESSOR or lt10 else 'START · ЗАЯВКА + КОНТАКТ')]:
 req(marker in source,f'WorkshopStart missing {marker}')
if POST_R31:
 for marker in ['The form is not ready yet. You can contact us directly.','Форма пока не готова к отправке. Можно связаться напрямую.']:
  req(marker in read('components/LeadForm.tsx'),f'LeadForm missing fail-closed fallback {marker}')
 req('useSyncExternalStore' in read('components/LeadForm.tsx'),'hydration-safe readiness hook')
 req('disabled={!ready || state === "sending"}' in read('components/LeadForm.tsx'),'disabled until browser capability check')
else:
 for marker in ['The application form requires JavaScript. Contact us directly instead — Telegram, WhatsApp, LINE or email, all listed below on this page.','Форма заявки работает только с включённым JavaScript. Напишите напрямую — Telegram, WhatsApp, LINE или email, контакты ниже на этой странице.']:
  req(marker in read('components/LeadForm.tsx'),f'LeadForm missing no-JS fallback {marker}')
for rel,en in [('deploy/live/start.html',False),('deploy/live/en/start.html',True)]:
 t=read(rel); prefix='/en' if en else ''
 req(t.lower().count('<form')==1,f'{rel}: exactly one form')
 for marker in ['id="application-form"','name="name"','name="audience"','name="contact"','name="goal"','name="privacyConsent"','name="adultConfirmation"','name="website"','data-adult-confirmation','data-lead-message','<script src="/start-brief.js"></script>']:
  req(marker in t,f'{rel}: missing {marker}')
 req(f'name="locale" value="{"en" if en else "ru"}"' in t,f'{rel}: locale')
 req(f'name="sourcePath" value="{prefix}/start"' in t,f'{rel}: sourcePath')
 expected_notice='The application form requires JavaScript. Contact us directly instead — Telegram, WhatsApp, LINE or email, all listed below on this page.' if en else 'Форма заявки работает только с включённым JavaScript. Напишите напрямую — Telegram, WhatsApp, LINE или email, контакты ниже на этой странице.'
 if POST_R31:
  locale='en' if en else 'ru'
  note, direct=__import__('build_site_r31_post_r7c').NOTE[locale]
  for token in ('data-lead-state="unready"','data-lead-readiness','data-lead-direct-contact','type="submit" disabled','src="/lead-form-runtime.js"',note,direct,'href="#contact-channels"'):
   if token=='href="#contact-channels"':
    req('<p class="formNote" data-lead-direct-contact><a href="#contact-channels">' in t,f'{rel}: direct fallback link bound to form')
   else:
    req(t.count(token)==1,f'{rel}: fail-closed fallback cardinality {token}')
 else:
  req(t.count('<noscript><p class="formNote">'+expected_notice+'</p></noscript>')==1,f'{rel}: exact no-JS application fallback')
 req('action=' not in t.lower(),f'{rel}: native action forbidden')
 for url in ['https://t.me/BiTFormer','mailto:robert@aiskillab.work','https://wa.me/66649701204','https://line.me/ti/p/~iwf555']:
  req(url in t,f'{rel}: direct fallback {url}')
legacy_brief=read('deploy/live/start-brief.js')
brief=read('deploy/live/lead-form-runtime.js') if POST_R31 else legacy_brief
if POST_R31:
 req('fetch("/api/lead"' not in legacy_brief,'legacy handler removed for separate runtime')
 if lt10:
  base = (ROOT / "public/lead-form-runtime.js").read_bytes()
  deployed = (LIVE / "lead-form-runtime.js").read_bytes()
  req(hashlib.sha256(base).hexdigest() == "cb0582dcccfb813112b06c70f9ab2638586af346383f2f9c919e4bea94b1cc17"
      and deployed.startswith(base)
      and hashlib.sha256(deployed[len(base):]).hexdigest() == "248e5d9410ace6ad72142983ac15f0fe36decbdcc10b40938b147a71a51eff1d",
      'source/static runtime parity with exact shipped intent adapter')
 else:
  req(read('deploy/live/lead-form-runtime.js')==read('public/lead-form-runtime.js'),'source/static runtime parity')
req(brief.count('fetch("/api/lead"')==1,'exact one same-origin fetch')
for marker in (['new FormData(form)','"Content-Type": "application/json"','data-adult-confirmation'] if POST_R31 else ['new FormData(form)','"Content-Type":"application/json"','data-adult-confirmation']):
 req(marker in brief,f'start runtime missing {marker}')
for bad in ['https://ai-skill-lab-ingress','XMLHttpRequest','localStorage','sessionStorage','document.cookie','sendBeacon(','WebSocket(']: req(bad not in brief,f'start runtime forbidden {bad}')
release_id=json.loads(read('deploy/live/_release.json')).get('release_id'); obj=json.loads(read('deploy/live/vercel.json')); rew=obj.get('rewrites',[])
expected_rewrites=[
 {'source':'/api/lead','destination':'https://ai-skill-lab-ingress.vercel.app/api/lead'},
 {'source':'/api/route','destination':'https://ai-skill-lab-ingress.vercel.app/api/route'},
]
from seo_method_static_release_profile_r1 import lineage_active as seo_method_active
if lt10 or seo_method_active() or release_id in {'E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 expected_rewrites.append({'source':'/api/event','destination':'https://ai-skill-lab-ingress.vercel.app/api/event'})
req(rew==expected_rewrites,'exact public API rewrites')
redirects=obj.get('redirects',[]); expected_redirects=[{'source':'/:path*','has':[{'type':'host','value':'ai-skill-lab.vercel.app'}],'destination':'https://aiskillab.work/:path*','permanent':True}]
req(redirects==(REDIRECTS + expected_redirects if lt10 else expected_redirects),'exact legacy public host redirect')
root=next((x for x in obj.get('headers',[]) if x.get('source')=='/(.*)'),{}); hdr={x.get('key'):x.get('value') for x in root.get('headers',[])}; csp=hdr.get('Content-Security-Policy','')
req("connect-src 'self'" in csp,'CSP connect self'); req("connect-src 'none'" not in csp,'CSP old connect none removed'); req("form-action 'none'" in csp,'CSP native form submit blocked'); req('*' not in csp,'CSP wildcard forbidden')
for rel in ['deploy/live/privacy.html','deploy/live/en/privacy.html']:
 t=read(rel)
 for marker in ['Dumanyan Robert','Thailand','robert@aiskillab.work','30 days' if rel.startswith('deploy/live/en/') else '30 дней','/api/lead']:
  req(marker in t,f'{rel}: privacy marker {marker}')
readme=read('README.md')
for marker in ['current public static release exposes two deliberate contact paths','First-party application form (current public mode)','same-origin `/api/lead`','NEXT_PUBLIC_LEAD_FORM_ENABLED=true` remains an ENV-bound Next-runtime capability']:
 req(marker in readme,f'README marker {marker}')
req('current public routes are contact-only' not in readme,'stale current contact-only README')
# R109B: public truth must match the enabled first-party form.
for rel,marker in [('app/faq/page.tsx','/start доступна собственная форма заявки'),('deploy/live/faq.html','/start доступна собственная форма заявки'),('app/en/faq/page.tsx','/en/start includes a first-party application form'),('deploy/live/en/faq.html','/en/start includes a first-party application form')]:
 t=read(rel); req(marker in t,f'{rel}: current form truth'); req('contact-only' not in t,f'{rel}: stale contact-only claim')
for rel,marker in [('deploy/live/terms.html','На сайте доступна форма заявки'),('deploy/live/en/terms.html','The website provides an application form')]:
 t=read(rel); req(marker in t,f'{rel}: application-form truth'); req('contact-only' not in t,f'{rel}: stale contact-only claim')
for rel,marker,stale in [('app/safety/page.tsx','Публичная форма заявки использует контакт взрослого','нет формы'),('deploy/live/safety.html','Публичная форма заявки использует контакт взрослого','На текущем сайте нет формы'),('app/en/safety/page.tsx','The public application form uses an adult contact','no form asking'),('deploy/live/en/safety.html','The public application form uses an adult contact','The current website has no form')]:
 t=read(rel); req(marker in t,f'{rel}: adult-contact form truth'); req(stale not in t,f'{rel}: stale no-form claim')
manifest=json.loads(read('deploy/live/_release.json')); req(manifest.get('schema')=='ai-skill-lab.static-release.v1','manifest schema'); req(lt10 or seo_method_active() or manifest.get('release_id') in {'R101B_D6_PUBLIC_FORM','R102_D7_CUSTOM_DOMAIN_CANONICAL','R103_D8_LEGACY_PUBLIC_HOST_REDIRECT','R109A_CRITICAL_VISUAL_FIX','R109A_REVIEW_REPAIR','R109D_404_LEGACY_HOST','R109B_TRUTH_FORM_ALIGNMENT','R109E_GLYPH_SPACING_VISUAL','R109F_STRUCTURED_DATA','R110A_OPERATOR_LEAD_INBOX','R110B_LEAD_TELEGRAM_NOTIFICATION','R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE','E2_GUIDES_R1','N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} ,'D6-or-newer release id'); expected_files=u1.profile()["file_count"] if u1.active() else 98 if manifest.get('release_id')=='T1_6F2_ADULT_FIRST_TASKS_R1' else 96 if manifest.get('release_id') in {'N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} else 94 if manifest.get('release_id') in {'A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1'} else 93 if manifest.get('release_id')=='A7_SAFETY_QUIZ_R1' else 92 if manifest.get('release_id')=='OG20_R1' else 72 if manifest.get('release_id') in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1'} else 71 if manifest.get('release_id') in {'E2_GUIDES_R1','N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1'} else 67 if manifest.get('release_id') in {'R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 66 if manifest.get('release_id') in {'R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY'} else 65 if manifest.get('release_id') in {'R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY'} else 63 if manifest.get('release_id') in {'R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY'} else 61 if manifest.get('release_id') in {'R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY'} else 59 if manifest.get('release_id') in {'R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD'} else 58; expected_files=(116 if lt10 else site_a2.verify()["static_assets"] if SUCCESSOR else 108 if POST_R31 else expected_files); req(manifest.get('file_count')==expected_files,f'{expected_files} release files')
actual={p.relative_to(LIVE).as_posix():(len(p.read_bytes()),hashlib.sha256(p.read_bytes()).hexdigest()) for p in LIVE.rglob('*') if p.is_file() and p.name!='_release.json'}; listed={x['path']:(x['size'],x['sha256']) for x in manifest.get('files',[])}; req(actual==listed,'manifest exact map'); aggregate=''.join(f'{p}\t{s}\t{h}\n' for p,(s,h) in sorted(actual.items())).encode(); req(hashlib.sha256(aggregate).hexdigest()==manifest.get('payload_sha256'),'manifest payload digest')
workflow=read('.github/workflows/static-qa.yml'); preflight=read('scripts/preflight_release.py')
for target in ['python scripts/check_workshop_d6.py','node scripts/check_public_form_runtime.mjs']:
 req(workflow.count(target)==1,f'workflow once {target}'); req(preflight.count(target.split(' ',1)[1])==1,f'preflight once {target}')
print(f'workshop_d6_checks={checks} files={manifest.get("file_count")} forms=2 rewrite={len(rew)}')
if errors:
 print('WORKSHOP_D6_FAIL'); [print('FAIL:',e) for e in errors]; sys.exit(1)
print('WORKSHOP_D6_PUBLIC_FORM_PASS')

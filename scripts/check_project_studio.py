#!/usr/bin/env python3
from pathlib import Path
import json
from source_paths import source_path
import re, sys, html, hashlib
import site_a1_a2_r2_successor as site_a2
SITE_A2=site_a2.active()
if SITE_A2:
    site_a2.verify()
    from adult_analytics_lineage import has_mobile_lang_focus_a11y
    exact={
      "app/(ru)/projects/page.tsx": "d4f04c665cdf3dcca9c464e646be6881c4e30acfdd4c93e02c38805b653bac60",
      "deploy/live/projects.html": (
          "a10bde261ef8f504f0c29c4b65d78fc61572cf9738453433eb1db480c6017706"
          if has_mobile_lang_focus_a11y()
          else "2f96255923562450e387c96840bc68349df689dae97a1f22827855aeeae6d002"
      ),
    }
    for name,want in exact.items():
        raw=(Path(__file__).resolve().parents[1]/name).read_bytes().replace(b"\r\n",b"\n")
        if hashlib.sha256(raw).hexdigest()!=want:
            raise ValueError("SITE_A2_PROJECTS_DENY exact RU proof: "+name)
ROOT=Path(__file__).resolve().parents[1]
E32 = json.loads((ROOT / "deploy/live/_release.json").read_text(encoding="utf-8")).get("release_id")  in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}
from seo_method_static_release_profile_r1 import verified_live_lineage
if verified_live_lineage():
    E32=True
errors=[]; checks=0
source=(ROOT/'components/ProjectStudio.tsx').read_text(encoding='utf-8')
ru_page=source_path(ROOT,'app/projects/page.tsx').read_text(encoding='utf-8')
en_page=source_path(ROOT,'app/en/projects/page.tsx').read_text(encoding='utf-8')
ru_static=html.unescape((ROOT/'deploy/live/projects.html').read_text(encoding='utf-8'))
en_static=html.unescape((ROOT/'deploy/live/en/projects.html').read_text(encoding='utf-8'))

titles_ru=['Детектив фактов','Мир и персонаж','Мини-игра','Research OS','AI assistant prototype','Mini-product','Personal research workflow','Process prototype','AI operating rules']
if E32:
    titles_ru = ['Детектив фактов','Мир и персонаж','Мини-игра','Система исследования',
                 'Прототип ИИ-помощника','Мини-продукт','Личный исследовательский процесс',
                 'Прототип рабочего процесса','Правила работы с ИИ']
titles_en=['Fact detective' ,'World & character','Mini game','Research OS','AI assistant prototype','Mini-product','Personal research workflow','Process prototype','AI operating rules']
for label,text,titles in [('source',source,titles_ru+titles_en),('static RU',ru_static,titles_ru),('static EN',en_static,titles_en)]:
    for title in titles:
        checks+=1
        if title not in text: errors.append(f'{label}: missing project {title!r}')
for label,text in [('page RU',ru_page),('page EN',en_page),('static RU',ru_static),('static EN',en_static)]:
    for marker in ['Project Studio','EXAMPLE OUTPUTS · NOT TESTIMONIALS']:
        checks+=1
        required = ('И мастерская проектов.' if SITE_A2 and label in ('page RU','static RU') and marker == 'Project Studio' else 'ПРИМЕРЫ РЕЗУЛЬТАТОВ · НЕ ОТЗЫВЫ' if E32 and label in ('page RU','static RU') and marker == 'EXAMPLE OUTPUTS · NOT TESTIMONIALS' else marker)
        if required not in text: errors.append(f'{label}: missing {required!r}')
for marker in ['goal','ai','human','artifact','data-project-tags','research','create','build','automate']:
    checks+=1
    if marker.lower() not in source.lower(): errors.append(f'source component: missing {marker!r}')
for label,text in [('static RU',ru_static),('static EN',en_static)]:
    checks+=1
    if text.count('data-project-tags=') != 9: errors.append(f'{label}: expected 9 project cards')
    checks+=1
    if text.count('data-project-filter=') != 5: errors.append(f'{label}: expected 5 filter buttons')
    for marker in ['data-project-studio','project-filter-status','data-project-filter','data-project-tags','<noscript>']:
        checks+=1
        if marker not in text: errors.append(f'{label}: missing {marker!r}')
for label,text,phrases in [
    ('RU',ru_page+ru_static,['не заявления о конкретных клиентах или учениках','ничего не отправляет']),
    ('EN',en_page+en_static,['not claims about specific clients or learners','sends nothing out'])
]:
    for phrase in phrases:
        checks+=1
        if phrase.lower() not in text.lower(): errors.append(f'{label}: missing honesty marker {phrase!r}')
for bad in ['client success story','реальный клиентский кейс','guaranteed outcome','гарантированный результат']:
    checks+=1
    if bad.lower() in (source+ru_page+en_page+ru_static+en_static).lower(): errors.append(f'forbidden claim: {bad}')
if errors:
    print(f'project_studio_checks={checks}')
    [print('FAIL:',e) for e in errors]
    sys.exit(1)
print(f'project_studio_checks={checks} cards=9 filters=5 surfaces=5')
print('PROJECT_STUDIO_PARITY_PASS')

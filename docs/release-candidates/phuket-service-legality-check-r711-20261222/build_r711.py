#!/usr/bin/env python3
"""Build isolated release candidate R711 (/phuket-service-legality-check).

REVIEW ONLY — does NOT modify deploy/live, sealed release manifests, or production.
Every text file is written with explicit UTF-8 encoding and LF line endings.
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
from pathlib import Path

CANDIDATE_DIR = Path(__file__).resolve().parent
REPO_ROOT = CANDIDATE_DIR.parents[2]
LIVE_PREVIEW_COPY = Path(r"D:\_EVIDENCE\TASKS\AGY_L02_R711_PREVIEW_20261222.html")

ORIGIN = "https://aiskillab.work"
ROUTE = "/phuket-service-legality-check"
CANONICAL = ORIGIN + ROUTE
SLUG = "phuket-service-legality-check"

TITLE = "Как проверить легальность сервиса на Пхукете | AI Skill Lab"
DESCRIPTION = "Как проверить юрлицо, лицензию и получателя оплаты на Пхукете до депозита: официальные реестры Таиланда (DBD, DOT, MOPH) и шаблон сверки с ИИ."
H1 = "Как проверить легальность сервиса на Пхукете"
TAGS = ["Пхукет", "Проверка контрагентов", "Реестры Таиланда", "Практический ИИ", "AI Skill Lab"]
DATE_MODIFIED = "2026-11-29"
SOURCES_CHECKED = "2026-12-03"

assert len(TITLE) == 59, f"Unexpected title len: {len(TITLE)}"
assert len(DESCRIPTION) == 142, f"Unexpected description len: {len(DESCRIPTION)}"

ORG_LD = {
    "@context": "https://schema.org",
    "@type": "EducationalOrganization",
    "@id": f"{ORIGIN}/#organization",
    "name": "AI Skill Lab",
    "url": ORIGIN,
    "email": "robert@aiskillab.work",
    "telephone": "+66649701204",
    "logo": f"{ORIGIN}/logo.png",
    "areaServed": [
        {"@type": "Place", "name": "Phuket, Thailand"},
        {"@type": "Place", "name": "Worldwide (online)"},
    ],
    "founder": {"@id": f"{ORIGIN}/about#person"},
    "sameAs": [
        "https://t.me/BiTFormer",
        "https://wa.me/66649701204",
        "https://line.me/ti/p/~iwf555",
    ],
    "description": "Практическое персональное обучение AI для взрослых, бизнеса, детей и подростков — online worldwide и в Phuket по договорённости.",
}

ARTICLE_LD = {
    "@context": "https://schema.org",
    "@type": "Article",
    "@id": f"{CANONICAL}#article",
    "headline": H1,
    "description": DESCRIPTION,
    "url": CANONICAL,
    "mainEntityOfPage": CANONICAL,
    "image": f"{ORIGIN}/og.png",
    "inLanguage": "ru",
    "dateModified": DATE_MODIFIED,
    "keywords": ", ".join(TAGS),
    "publisher": {"@id": f"{ORIGIN}/#organization"},
}

BREADCRUMB_LD = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "@id": f"{CANONICAL}#breadcrumbs",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": f"{ORIGIN}/"},
        {"@type": "ListItem", "position": 2, "name": "Пхукет", "item": f"{ORIGIN}/phuket"},
        {"@type": "ListItem", "position": 3, "name": H1, "item": CANONICAL},
    ],
}

RECORD_FIELDS = [
    ("Услуга и адрес филиала", "Название услуги, район и фактический адрес места оказания."),
    ("Торговое название и сторона договора", "Бренд из объявления и с кем именно вы заключаете договор."),
    ("Юрлицо из DBD / на лицензии", "Зарегистрированное название на тайском и английском языках."),
    ("Регистрационный номер компании", "Номер из DBD DataWarehouse+ без лишних пробелов."),
    ("Держатель и номер профильной лицензии", "Оператор тура (DOT) или заведение спа/массажа (MOPH HSS)."),
    ("Реестр, ссылка, дата проверки и видимый статус", "Например, DOT License Check, дата и статус «ปกติ» или пометка «не проверено»."),
    ("Получатель денег и основание принять платёж", "Совпадает ли счёт с держателем лицензии; если нет — письменное подтверждение полномочий."),
    ("Что подтверждено и что осталось проверить", "Открытые вопросы, которые нужно закрыть до внесения депозита."),
]

COPY_TEMPLATE = "\n".join(
    [
        "Проверка сервиса на Пхукете — шаблон записи",
        "Услуга и адрес филиала: ",
        "Торговое название и сторона договора: ",
        "Юрлицо из DBD / на лицензии: ",
        "Регистрационный номер компании: ",
        "Держатель и номер профильной лицензии: ",
        "Реестр, ссылка, дата проверки и видимый статус: ",
        "Получатель денег и основание принять платёж: ",
        "Что подтверждено и что осталось проверить: ",
    ]
)


def ld_json_tag(obj: dict) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def build_html() -> str:
    tags_html = " · ".join(TAGS)
    rows_html = "".join(
        f"<tr><td><strong>{label}</strong></td><td>{hint}</td></tr>"
        for label, hint in RECORD_FIELDS
    )
    head = (
        '<!doctype html><html lang="ru"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="description" content="{DESCRIPTION}">'
        '<meta name="theme-color" content="#0b0d10">'
        f"<title>{TITLE}</title>"
        f'<link rel="canonical" href="{CANONICAL}">'
        f'<link rel="alternate" hreflang="ru" href="{CANONICAL}">'
        f'<link rel="alternate" hreflang="x-default" href="{CANONICAL}">'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
        '<link rel="icon" href="/favicon.ico" sizes="any">'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">'
        '<link rel="manifest" href="/site.webmanifest">'
        '<meta property="og:type" content="article">'
        '<meta property="og:site_name" content="AI Skill Lab · Phuket">'
        '<meta property="og:locale" content="ru_RU">'
        f'<meta property="og:title" content="{TITLE}">'
        f'<meta property="og:description" content="{DESCRIPTION}">'
        f'<meta property="og:url" content="{CANONICAL}">'
        f'<meta property="og:image" content="{ORIGIN}/og.png">'
        '<meta property="og:image:alt" content="AI Skill Lab · Phuket">'
        '<meta property="og:image:width" content="1200">'
        '<meta property="og:image:height" content="630">'
        '<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{TITLE}">'
        f'<meta name="twitter:description" content="{DESCRIPTION}">'
        f'<meta name="twitter:image" content="{ORIGIN}/og.png">'
        '<link rel="preload" href="/fonts/Onest-ru-en.woff2" as="font" type="font/woff2" crossorigin>'
        '<link rel="preload" href="/fonts/Unbounded-ru-en.woff2" as="font" type="font/woff2" crossorigin>'
        '<link rel="stylesheet" href="/workshop.css">'
        + ld_json_tag(ORG_LD)
        + ld_json_tag(ARTICLE_LD)
        + ld_json_tag(BREADCRUMB_LD)
        + "</head>"
    )

    header = (
        '<body><div class="workshopPage"><a class="skip" href="#main">К содержанию</a>'
        '<header class="workshopHeader">'
        '<a class="workshopBrand" href="/" aria-label="AI Skill Lab — Home">'
        '<span class="workshopMark" aria-hidden="true"><svg viewBox="0 0 24 24">'
        '<path fill-rule="evenodd" d="M12 1 23 23H1Zm-1 9h2L16 14H8Zm-1.5 6h5L19 23H5Z"/></svg></span>'
        "<span>AI SKILL LAB</span></a>"
        '<input class="workshopMenuToggle" type="checkbox" id="workshop-menu" aria-label="Открыть меню" aria-controls="workshop-nav">'
        '<label class="workshopBurger" for="workshop-menu" aria-hidden="true"><span></span><span></span><span></span></label>'
        '<nav class="workshopMenu" id="workshop-nav" aria-label="Основная навигация">'
        '<a href="/personal">Взрослые</a><a href="/teens">Подростки</a><a href="/kids">Дети</a>'
        '<a href="/business">Бизнес</a><a href="/studio">Студия</a><a href="/pricing">Цены</a></nav>'
        '<div class="workshopActions">'
        '<a class="workshopUtility" href="/proof" aria-label="Инструменты">Инструменты</a>'
        '<button class="workshopUtility" hidden type="button" data-lab-command-open aria-haspopup="dialog" '
        'aria-controls="lab-command" aria-keyshortcuts="Control+K Meta+K" aria-label="Открыть инструменты">Инструменты</button>'
        '<a class="workshopPrimary" href="/start">Открыть заявку</a></div></header>'
    )

    main = (
        '<main id="main" class="guideMain"><article class="guideArticle">'
        '<nav class="guideBreadcrumbs" aria-label="Хлебные крошки">'
        '<a href="/">Главная</a><span> / </span><a href="/phuket">Пхукет</a></nav>'
        '<header class="guideArticleHeader">'
        '<span>ГАЙД · AI SKILL LAB</span>'
        f"<h1>{H1}</h1>"
        '<p class="guideLead">Вы бронируете экскурсию из Чалонга. В объявлении стоит английское название агентства, '
        'на фото лицензии — тайское название компании, а в счёте указан третий получатель. До внесения депозита '
        'выясните три вещи: кто заключает с вами договор, на кого оформлено разрешение и кто уполномочен принять оплату.</p>'
        f'<p class="guideReviewMeta">Обновлено 29 ноября 2026 · отклик реестров DOT и MOPH проверен 3 декабря 2026 (HTTP 200) · Теги: {tags_html}</p>'
        "</header>"
        '<nav class="guideToc" aria-label="Оглавление"><strong>Оглавление</strong><ol>'
        '<li><a href="#section-1">Установите, с кем вы договариваетесь</a></li>'
        '<li><a href="#section-2">Выберите реестр по услуге</a></li>'
        '<li><a href="#section-3">Проверьте связь с оплатой</a></li>'
        '<li><a href="#section-4">Сохраните короткую запись</a></li>'
        '<li><a href="#section-5">Нужна помощь с практическим ИИ на Пхукете?</a></li>'
        "</ol></nav>"
        '<div class="guideBody">'
        '\n<h2 id="section-1">Установите, с кем вы договариваетесь</h2>'
        "\n<p>Попросите зарегистрированное название на тайском, регистрационный номер компании, адрес места оказания услуги и реквизиты для оплаты. Если бронируете через посредника, уточните, кто организует экскурсию или обслуживает вас на месте. Сохраните исходное предложение и счёт, чтобы потом сравнить реквизиты.</p>"
        "\n<blockquote><p>Можно написать по-английски: “Could you send me the operator’s registered Thai name, company registration number, licence number and service address? Who will issue the receipt and receive the deposit?”</p></blockquote>"
        '\n<p>Если поставщик назвал тайское юридическое лицо, откройте <a href="https://datawarehouse.dbd.go.th/" target="_blank" rel="noopener">DBD DataWarehouse+</a> (или войдите со страницы <a href="https://www.dbd.go.th/" target="_blank" rel="noopener">Департамента развития бизнеса DBD</a>). Введите регистрационный номер или название на тайском. Сверьте название и статус с данными в счёте. Различайте адрес зарегистрированного офиса и место оказания услуги: у филиала адрес может отличаться. Попросите документы, связывающие филиал или торговую марку с компанией. Запись в DBD отвечает на вопрос о регистрации юрлица. Разрешение на конкретную услугу проверяется отдельно. Запись в реестре сама по себе не гарантирует добросовестность поставщика или безопасность платежа. Если официальный поиск недоступен, отметьте проверку как незавершённую.</p>'
        '\n<h2 id="section-2">Выберите реестр по услуге</h2>'
        '\n<p><strong>Экскурсия или турпакет.</strong> Откройте сайт Департамента туризма Таиланда <a href="https://www.dot.go.th" target="_blank" rel="noopener">dot.go.th</a> и раздел <a href="https://esvcs.dot.go.th/e-service/LicenseInformationPage" target="_blank" rel="noopener">License Check</a>. Найдите оператора по названию или номеру лицензии и сопоставьте данные с ваучером. В <a href="https://region2.prd.go.th/th/content/category/detail/id/9/iid/171354" target="_blank" rel="noopener">государственной инструкции</a> статус «ปกติ» обозначает нормальный статус регистрации; он не подтверждает безопасность конкретной сделки. Зафиксируйте дату, номер и видимый статус. Если депозит принимает агентство, запросите письменное подтверждение полномочий на получение оплаты за это бронирование.</p>'
        '\n<p><strong>Спа или оздоровительный массаж.</strong> Используйте официальный поиск заведений HSS Минздрава Таиланда: <a href="https://spa-services.hss.moph.go.th/permit/spa/establishment" target="_blank" rel="noopener">spa-services.hss.moph.go.th/permit/spa/establishment</a> (корень реестра: <a href="https://spa-services.hss.moph.go.th" target="_blank" rel="noopener">spa-services.hss.moph.go.th</a>; резервный вход: <a href="https://hss.moph.go.th/spa-service/" target="_blank" rel="noopener">hss.moph.go.th/spa-service</a>). Введите название заведения или номер разрешения и сопоставьте запись с адресом нужного салона. Документы другого филиала или сведения о специалисте не заменяют проверку самого заведения. Если запись не найдена, воспользуйтесь указанным ведомством каналом связи и зафиксируйте статус как непроверенный.</p>'
        '\n<h2 id="section-3">Проверьте связь с оплатой</h2>'
        "\n<p><strong>Учебный пример.</strong> В реестре совпали номер лицензии и тайское название туроператора, а агент просит перевести депозит на личный счёт. Зафиксируйте оба факта отдельно. Уточните у оператора по независимо найденному контакту, кому он разрешил принять этот платёж и кто выдаст квитанцию. До ответа оставьте депозит у себя. Разные названия сами по себе ещё не доказывают нарушение.</p>"
        "\n<p>Если официальный поиск ничего не вернул, попробуйте номер без лишних пробелов и написание с документа на тайском. Запишите, что именно вы искали. При недоступном реестре сохраните дату попытки и контакты ведомства. Отложите предоплату до выяснения статуса, если существенное расхождение остаётся.</p>"
        '\n<h2 id="section-4">Сохраните короткую запись</h2>'
        "\n<p>Удобная мобильная таблица полей для быстрой фиксации результатов проверки:</p>"
        f'\n<div class="guideTableWrap"><table><thead><tr><th>Поле проверки</th><th>Что записать</th></tr></thead><tbody>{rows_html}</tbody></table></div>'
        "\n<p>Копируемый шаблон для заметок в телефоне:</p>"
        f"\n<pre><code>{COPY_TEMPLATE}</code></pre>"
        "\n<p>Если пользуетесь ИИ, поручите ему сопоставить названия на тайском и английском, отметить расхождения и подготовить вопросы. Номера, написание имён и статус перенесите в запись после сверки с оригиналом.</p>"
        '\n<h2 id="section-5">Нужна помощь с практическим ИИ на Пхукете?</h2>'
        '\n<ul>'
        '<li><a href="https://aiskillab.work/phuket">Обучение и 1-on-1 / командные воркшопы AI Skill Lab на Пхукете</a></li>'
        '<li><a href="https://bitevo.work/phuket-ai-workflow" target="_blank" rel="noopener">Фиксированное внедрение ИИ-процессов для бизнеса на Пхукете (от 15 000 THB)</a></li>'
        "</ul>"
        "\n</div>"
        '<p class="guideCrosslink"><a href="https://aiskillab.work/phuket">Обучение ИИ на Пхукете →</a></p>'
        "</article></main>"
    )

    reach_and_footer = (
        '<section class="reachBlock"><div class="reachIntro"><h2>Как написать</h2>'
        '<p>Оставьте заявку или используйте прямой канал; для несовершеннолетнего контакт ведёт взрослый.</p></div>'
        '<div class="reachActions"><a class="reachStart" href="/start">Открыть заявку</a></div>'
        '<div class="reachChannels">'
        '<a href="https://t.me/BiTFormer" target="_blank" rel="noopener noreferrer">Telegram</a>'
        '<a href="https://wa.me/66649701204" target="_blank" rel="noopener noreferrer"><strong>WhatsApp</strong><span>+66 64 970 1204</span></a>'
        '<a href="https://line.me/ti/p/~iwf555" target="_blank" rel="noopener noreferrer"><strong>LINE</strong><span>iwf555</span></a>'
        '<a href="mailto:robert@aiskillab.work"><strong>Почта</strong><span>robert@aiskillab.work</span></a></div>'
        '<p class="reachReply">Ответ в течение 1–2 рабочих дней.</p></section>'
        '<footer class="workshopFooter"><div><strong>AI Skill Lab</strong><span>Практический ИИ · онлайн / Пхукет</span></div>'
        '<nav aria-label="Подвал"><a href="/faq">Вопросы</a><a href="/guides">Гайды</a><a href="/about">О проекте</a>'
        '<a href="/challenge">Задание</a><a href="/build">Как сделан сайт</a><a href="/proof">Примеры и проверка</a>'
        '<a href="/pricing">Цены</a><a href="/start">Открыть заявку</a><a href="/kids">Дети</a>'
        '<a href="/teens">Подростки</a><a href="/parents">Родителям</a><a href="/personal">Взрослые</a>'
        '<a href="/business">Бизнес</a></nav>'
        '<nav class="workshopFooterExplore" aria-label="Метод, программа и Пхукет">'
        '<a href="/method">Метод</a><a href="/curriculum">Программа</a><a href="/phuket">Пхукет</a>'
        '<a class="workshopButton" href="/phuket-universe" data-universe-event="universe_click" aria-label="Вселенная Пхукета">'
        '<svg viewBox="0 0 34 34" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8">'
        '<ellipse cx="17" cy="17" rx="15" ry="9" transform="rotate(-16 17 17)"></ellipse>'
        '<circle cx="17" cy="17" r="5"></circle>'
        '<circle cx="30" cy="12.5" r="2.8" fill="currentColor" stroke="none"></circle></svg> Phuket Universe</a></nav>'
        '<span>© 2026</span></footer>'
        '<dialog class="labDialog" id="lab-command" aria-label="Open Lab Command"></dialog>'
        '<script src="/lab-command.js" defer></script></div>'
        '<script defer src="/_vercel/insights/script.js"></script>'
        '<script src="/phuket-universe-events.js" defer></script></body></html>\n'
    )
    return head + header + main + reach_and_footer


def build_tsx() -> str:
    rows_jsx = "\n".join(
        f'                  <tr><td><strong>{label}</strong></td><td>{hint}</td></tr>'
        for label, hint in RECORD_FIELDS
    )
    return f'''import type {{ Metadata }} from "next";
import Link from "next/link";
import {{ WorkshopEditorial }} from "@/components/workshop/WorkshopEditorial";
import {{ JsonLd }} from "@/components/JsonLd";

const CANONICAL = "{CANONICAL}";
const TITLE = "{TITLE}";
const DESCRIPTION = "{DESCRIPTION}";
const H1 = "{H1}";
const TAGS = {json.dumps(TAGS, ensure_ascii=False)};

const articleSchema = {json.dumps(ARTICLE_LD, ensure_ascii=False, indent=2)};

const breadcrumbSchema = {json.dumps(BREADCRUMB_LD, ensure_ascii=False, indent=2)};

const COPY_TEMPLATE = {json.dumps(COPY_TEMPLATE, ensure_ascii=False)};

export const metadata: Metadata = {{
  title: {{ absolute: TITLE }},
  description: DESCRIPTION,
  keywords: TAGS,
  alternates: {{ canonical: "{ROUTE}" }},
  openGraph: {{
    type: "article",
    siteName: "AI Skill Lab · Phuket",
    locale: "ru_RU",
    title: TITLE,
    description: DESCRIPTION,
    url: CANONICAL,
    images: [{{ url: "{ORIGIN}/og.png", width: 1200, height: 630, alt: "AI Skill Lab · Phuket" }}],
  }},
  twitter: {{
    card: "summary_large_image",
    title: TITLE,
    description: DESCRIPTION,
    images: ["{ORIGIN}/og.png"],
  }},
}};

export default function Page() {{
  return (
    <WorkshopEditorial locale="ru" alternateHref="/phuket">
      <JsonLd data={{articleSchema}} />
      <JsonLd data={{breadcrumbSchema}} />
      <main id="main" className="guideMain">
        <article className="guideArticle">
          <nav className="guideBreadcrumbs" aria-label="Хлебные крошки">
            <Link href="/">Главная</Link><span> / </span><Link href="/phuket">Пхукет</Link>
          </nav>
          <header className="guideArticleHeader">
            <span>ГАЙД · AI SKILL LAB</span>
            <h1>{{H1}}</h1>
            <p className="guideLead">
              Вы бронируете экскурсию из Чалонга. В объявлении стоит английское название агентства,
              на фото лицензии — тайское название компании, а в счёте указан третий получатель.
              До внесения депозита выясните три вещи: кто заключает с вами договор, на кого оформлено
              разрешение и кто уполномочен принять оплату.
            </p>
            <p className="guideReviewMeta">
              Обновлено 29 ноября 2026 · отклик реестров DOT и MOPH проверен 3 декабря 2026 (HTTP 200) · Теги: {{TAGS.join(" · ")}}
            </p>
          </header>
          <nav className="guideToc" aria-label="Оглавление">
            <strong>Оглавление</strong>
            <ol>
              <li><a href="#section-1">Установите, с кем вы договариваетесь</a></li>
              <li><a href="#section-2">Выберите реестр по услуге</a></li>
              <li><a href="#section-3">Проверьте связь с оплатой</a></li>
              <li><a href="#section-4">Сохраните короткую запись</a></li>
              <li><a href="#section-5">Нужна помощь с практическим ИИ на Пхукете?</a></li>
            </ol>
          </nav>
          <div className="guideBody">
            <h2 id="section-1">Установите, с кем вы договариваетесь</h2>
            <p>Попросите зарегистрированное название на тайском, регистрационный номер компании, адрес места оказания услуги и реквизиты для оплаты. Если бронируете через посредника, уточните, кто организует экскурсию или обслуживает вас на месте. Сохраните исходное предложение и счёт, чтобы потом сравнить реквизиты.</p>
            <blockquote><p>Можно написать по-английски: “Could you send me the operator’s registered Thai name, company registration number, licence number and service address? Who will issue the receipt and receive the deposit?”</p></blockquote>
            <p>Если поставщик назвал тайское юридическое лицо, откройте <a href="https://datawarehouse.dbd.go.th/" target="_blank" rel="noopener">DBD DataWarehouse+</a> (или войдите со страницы <a href="https://www.dbd.go.th/" target="_blank" rel="noopener">Департамента развития бизнеса DBD</a>). Введите регистрационный номер или название на тайском. Сверьте название и статус с данными в счёте. Различайте адрес зарегистрированного офиса и место оказания услуги: у филиала адрес может отличаться. Попросите документы, связывающие филиал или торговую марку с компанией. Запись в DBD отвечает на вопрос о регистрации юрлица. Разрешение на конкретную услугу проверяется отдельно. Запись в реестре сама по себе не гарантирует добросовестность поставщика или безопасность платежа. Если официальный поиск недоступен, отметьте проверку как незавершённую.</p>
            <h2 id="section-2">Выберите реестр по услуге</h2>
            <p><strong>Экскурсия или турпакет.</strong> Откройте сайт Департамента туризма Таиланда <a href="https://www.dot.go.th" target="_blank" rel="noopener">dot.go.th</a> и раздел <a href="https://esvcs.dot.go.th/e-service/LicenseInformationPage" target="_blank" rel="noopener">License Check</a>. Найдите оператора по названию или номеру лицензии и сопоставьте данные с ваучером. В <a href="https://region2.prd.go.th/th/content/category/detail/id/9/iid/171354" target="_blank" rel="noopener">государственной инструкции</a> статус «ปกติ» обозначает нормальный статус регистрации; он не подтверждает безопасность конкретной сделки. Зафиксируйте дату, номер и видимый статус. Если депозит принимает агентство, запросите письменное подтверждение полномочий на получение оплаты за это бронирование.</p>
            <p><strong>Спа или оздоровительный массаж.</strong> Используйте официальный поиск заведений HSS Минздрава Таиланда: <a href="https://spa-services.hss.moph.go.th/permit/spa/establishment" target="_blank" rel="noopener">spa-services.hss.moph.go.th/permit/spa/establishment</a> (корень реестра: <a href="https://spa-services.hss.moph.go.th" target="_blank" rel="noopener">spa-services.hss.moph.go.th</a>; резервный вход: <a href="https://hss.moph.go.th/spa-service/" target="_blank" rel="noopener">hss.moph.go.th/spa-service</a>). Введите название заведения или номер разрешения и сопоставьте запись с адресом нужного салона. Документы другого филиала или сведения о специалисте не заменяют проверку самого заведения. Если запись не найдена, воспользуйтесь указанным ведомством каналом связи и зафиксируйте статус как непроверенный.</p>
            <h2 id="section-3">Проверьте связь с оплатой</h2>
            <p><strong>Учебный пример.</strong> В реестре совпали номер лицензии и тайское название туроператора, а агент просит перевести депозит на личный счёт. Зафиксируйте оба факта отдельно. Уточните у оператора по независимо найденному контакту, кому он разрешил принять этот платёж и кто выдаст квитанцию. До ответа оставьте депозит у себя. Разные названия сами по себе ещё не доказывают нарушение.</p>
            <p>Если официальный поиск ничего не вернул, попробуйте номер без лишних пробелов и написание с документа на тайском. Запишите, что именно вы искали. При недоступном реестре сохраните дату попытки и контакты ведомства. Отложите предоплату до выяснения статуса, если существенное расхождение остаётся.</p>
            <h2 id="section-4">Сохраните короткую запись</h2>
            <p>Удобная мобильная таблица полей для быстрой фиксации результатов проверки:</p>
            <div className="guideTableWrap">
              <table>
                <thead><tr><th>Поле проверки</th><th>Что записать</th></tr></thead>
                <tbody>
{rows_jsx}
                </tbody>
              </table>
            </div>
            <p>Копируемый шаблон для заметок в телефоне:</p>
            <pre><code>{{COPY_TEMPLATE}}</code></pre>
            <p>Если пользуетесь ИИ, поручите ему сопоставить названия на тайском и английском, отметить расхождения и подготовить вопросы. Номера, написание имён и статус перенесите в запись после сверки с оригиналом.</p>
            <h2 id="section-5">Нужна помощь с практическим ИИ на Пхукете?</h2>
            <ul>
              <li><a href="https://aiskillab.work/phuket">Обучение и 1-on-1 / командные воркшопы AI Skill Lab на Пхукете</a></li>
              <li><a href="https://bitevo.work/phuket-ai-workflow" target="_blank" rel="noopener">Фиксированное внедрение ИИ-процессов для бизнеса на Пхукете (от 15 000 THB)</a></li>
            </ul>
          </div>
          <p className="guideCrosslink"><a href="https://aiskillab.work/phuket">Обучение ИИ на Пхукете →</a></p>
        </article>
      </main>
    </WorkshopEditorial>
  );
}}
'''


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_lf(path: Path, text: str) -> tuple[str, int]:
    data = text.replace("\r\n", "\n").encode("utf-8")
    path.write_bytes(data)
    return sha256_bytes(data), len(data)


def main() -> int:
    html_text = build_html()
    tsx_text = build_tsx()

    html_path = CANDIDATE_DIR / "phuket-service-legality-check.html"
    tsx_path = CANDIDATE_DIR / "page.tsx"

    html_sha, html_bytes = write_lf(html_path, html_text)
    tsx_sha, tsx_bytes = write_lf(tsx_path, tsx_text)

    if LIVE_PREVIEW_COPY.parent.exists():
        LIVE_PREVIEW_COPY.write_bytes(html_path.read_bytes())

    script_hashes = sorted(
        {
            "'sha256-" + base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode("ascii") + "'"
            for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html_text, re.S)
        }
    )

    builder_sha = sha256_bytes((CANDIDATE_DIR / "build_r711.py").read_bytes())
    verifier_path = CANDIDATE_DIR / "verify_r711.py"
    verifier_sha = sha256_bytes(verifier_path.read_bytes()) if verifier_path.exists() else None

    diff_json_path = Path(r"D:\_EVIDENCE\TASKS\AGY_L02_LIVE_VS_MAIN_116_DIFF_20261222.json")
    live_sync_summary = {
        "origin_main_head": "b76fbcf4c42104a57c80d6a6a59df9d936b039a",
        "origin_main_release_id": "AISL_RESTORED_GUIDES_R1_20261122",
        "live_release_id": "SEO_AHREFS_ONLY_20261216_R1",
        "paths_matched": "116/116",
        "manifest_diff_count": 5,
        "http_served_diffs": [
            "en/guides/ai-first-tasks-for-adults.html",
            "en/guides/ai-pilot-for-small-business.html",
            "guides/ai-pilot-for-small-business.html",
            "lead-form-runtime.js",
        ],
        "non_http_config_diff": ["vercel.json"],
        "guide_238_pairs_preserved": [
            "/guides/ai-start-for-adults",
            "/en/guides/ai-start-for-adults",
            "/guides/ai-safety-for-kids",
            "/en/guides/ai-safety-for-kids",
            "/guides/ai-pilot-for-small-business",
            "/en/guides/ai-pilot-for-small-business",
            "/guides/ai-first-tasks-for-adults",
            "/en/guides/ai-first-tasks-for-adults",
        ],
    }
    if diff_json_path.exists():
        diff_data = json.loads(diff_json_path.read_text(encoding="utf-8"))
        live_sync_summary["live_release_manifest_sha256"] = diff_data.get("live_release_manifest_sha256")
        live_sync_summary["manifest_diff_count"] = diff_data.get("manifest_diff_count")

    manifest = {
        "schema": "ai-skill-lab.release-candidate.r711.v1",
        "status": "RELEASE_HOLD_DRAFT_CANDIDATE_NOT_ADMITTED",
        "route": ROUTE,
        "canonical_url": CANONICAL,
        "lang": "ru",
        "seo_title": TITLE,
        "seo_title_len": len(TITLE),
        "meta_description": DESCRIPTION,
        "meta_description_len": len(DESCRIPTION),
        "h1": H1,
        "tags": TAGS,
        "date_modified": DATE_MODIFIED,
        "sources_checked_date": SOURCES_CHECKED,
        "target_deploy_path": f"deploy/live/{SLUG}.html",
        "target_next_path": f"app/(ru)/{SLUG}/page.tsx",
        "sitemap_entry": f"<url><loc>{CANONICAL}</loc><lastmod>{DATE_MODIFIED}</lastmod></url>",
        "jsonld_csp_script_hashes": script_hashes,
        "files": {
            "phuket-service-legality-check.html": {"sha256": html_sha, "bytes": html_bytes},
            "page.tsx": {"sha256": tsx_sha, "bytes": tsx_bytes},
            "build_r711.py": {"sha256": builder_sha, "bytes": (CANDIDATE_DIR / "build_r711.py").stat().st_size},
            "verify_r711.py": {"sha256": verifier_sha, "bytes": verifier_path.stat().st_size if verifier_path.exists() else 0},
        },
        "live_vs_main_116_summary": live_sync_summary,
        "open_promotion_gates": [
            "HOLD D02: reconcile live SEO_AHREFS_ONLY_20261216_R1 (incl. vercel.json) before promoting into deploy/live/",
            "Owner decision: RU-only route exemption vs EN counterpart for next-renderer-language-parity.yml and guide_route_admission.py",
            "Owner explicit approval required before merge or vercel --prod deploy",
        ],
    }

    manifest_path = CANDIDATE_DIR / "R711_RELEASE_MANIFEST.json"
    m_sha, m_bytes = write_lf(manifest_path, json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"manifest_sha256": m_sha, "manifest_bytes": m_bytes, "html_sha256": html_sha, "tsx_sha256": tsx_sha, "csp_hashes": script_hashes}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

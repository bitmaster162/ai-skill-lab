import type { Metadata } from "next";
import Link from "next/link";
import { WorkshopEditorial } from "@/components/workshop/WorkshopEditorial";
import { JsonLd } from "@/components/JsonLd";

const CANONICAL = "https://aiskillab.work/phuket-service-legality-check";
const TITLE = "Проверка легальности сервиса на Пхукете с ИИ — AI Skill Lab";
const DESCRIPTION = "Как проверить юрлицо, лицензию и получателя оплаты на Пхукете до депозита: официальные реестры Таиланда (DBD, DOT, MOPH) и шаблон сверки с ИИ.";
const H1 = "Как проверить легальность сервиса на Пхукете";
const TAGS = ["Пхукет", "Проверка контрагентов", "Реестры Таиланда", "Практический ИИ", "AI Skill Lab"];

const articleSchema = {
  "@context": "https://schema.org",
  "@type": "Article",
  "@id": "https://aiskillab.work/phuket-service-legality-check#article",
  "headline": "Как проверить легальность сервиса на Пхукете",
  "description": "Как проверить юрлицо, лицензию и получателя оплаты на Пхукете до депозита: официальные реестры Таиланда (DBD, DOT, MOPH) и шаблон сверки с ИИ.",
  "url": "https://aiskillab.work/phuket-service-legality-check",
  "mainEntityOfPage": "https://aiskillab.work/phuket-service-legality-check",
  "image": "https://aiskillab.work/og.png",
  "inLanguage": "ru",
  "dateModified": "2026-12-22",
  "keywords": "Пхукет, Проверка контрагентов, Реестры Таиланда, Практический ИИ, AI Skill Lab",
  "publisher": {
    "@id": "https://aiskillab.work/#organization"
  }
};

const breadcrumbSchema = {
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "@id": "https://aiskillab.work/phuket-service-legality-check#breadcrumbs",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Главная",
      "item": "https://aiskillab.work/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Пхукет",
      "item": "https://aiskillab.work/phuket"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Как проверить легальность сервиса на Пхукете",
      "item": "https://aiskillab.work/phuket-service-legality-check"
    }
  ]
};

const COPY_TEMPLATE = "Проверка сервиса на Пхукете — шаблон записи\nУслуга и адрес филиала: \nТорговое название и сторона договора: \nЮрлицо из DBD / на лицензии: \nРегистрационный номер компании: \nДержатель и номер профильной лицензии: \nРеестр, ссылка, дата проверки и видимый статус: \nПолучатель денег и основание принять платёж: \nЧто подтверждено и что осталось проверить: ";

export const metadata: Metadata = {
  title: { absolute: "Проверка легальности сервиса на Пхукете с ИИ — AI Skill Lab" },
  description: "Как проверить юрлицо, лицензию и получателя оплаты на Пхукете до депозита: официальные реестры Таиланда (DBD, DOT, MOPH) и шаблон сверки с ИИ.",
  keywords: TAGS,
  alternates: { canonical: "/phuket-service-legality-check", languages: { ru: "/phuket-service-legality-check", en: "/en/phuket-service-legality-check" } },
  openGraph: {
    type: "article",
    siteName: "AI Skill Lab · Phuket",
    locale: "ru_RU",
    title: TITLE,
    description: DESCRIPTION,
    url: CANONICAL,
    images: [{ url: "https://aiskillab.work/og.png", width: 1200, height: 630, alt: "AI Skill Lab · Phuket" }],
  },
  twitter: {
    card: "summary_large_image",
    title: TITLE,
    description: DESCRIPTION,
    images: ["https://aiskillab.work/og.png"],
  },
};

export default function PhuketServiceLegalityCheckPage() {
  return (
    <WorkshopEditorial locale="ru" alternateHref="/en/phuket-service-legality-check">
      <JsonLd data={articleSchema} />
      <JsonLd data={breadcrumbSchema} />
      <main id="main" className="guideMain">
        <article className="guideArticle">
          <nav className="guideBreadcrumbs" aria-label="Хлебные крошки">
            <Link href="/">Главная</Link><span> / </span><Link href="/phuket">Пхукет</Link>
          </nav>
          <header className="guideArticleHeader">
            <span>ГАЙД · AI SKILL LAB</span>
            <h1>{H1}</h1>
            <p className="guideLead">Вы бронируете экскурсию из Чалонга. В объявлении стоит английское название агентства, на фото лицензии — тайское название компании, а в счёте указан третий получатель. До внесения депозита выясните три вещи: кто заключает с вами договор, на кого оформлено разрешение и кто уполномочен принять оплату. С помощью ИИ удобно сопоставить названия и подготовить вопросы, а финальные номера всегда проверяются в официальных реестрах.</p>
            <p className="guideReviewMeta">Обновлено 22 декабря 2026 · отклик реестров DOT и MOPH проверен 3 декабря 2026 (HTTP 200) · Теги: Пхукет · Проверка контрагентов · Реестры Таиланда · Практический ИИ · AI Skill Lab</p>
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
            <p><strong>Экскурсия или турпакет.</strong> Откройте сайт Департамента туризма Таиланда <a href="https://www.dot.go.th" target="_blank" rel="noopener">dot.go.th</a> и раздел <a href="https://esvcs.dot.go.th/e-service/LicenseInformationPage" target="_blank" rel="noopener">License Check</a>. Найдите оператора по названию или номеру лицензии и сопоставьте данные с ваучером. В <a href="https://region2.prd.go.th/th/content/category/detail/id/9/iid/171354" target="_blank" rel="noopener">государственной инструкции</a> тайский статус «pokati» обозначает нормальный статус регистрации; он не подтверждает безопасность конкретной сделки. Зафиксируйте дату, номер и видимый статус. Если депозит принимает агентство, запросите письменное подтверждение полномочий на получение оплаты за это бронирование.</p>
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
                  <tr><td><strong>Услуга и адрес филиала</strong></td><td>Название услуги, район и фактический адрес места оказания.</td></tr>
                  <tr><td><strong>Торговое название и сторона договора</strong></td><td>Бренд из объявления и с кем именно вы заключаете договор.</td></tr>
                  <tr><td><strong>Юрлицо из DBD / на лицензии</strong></td><td>Зарегистрированное название на тайском и английском языках.</td></tr>
                  <tr><td><strong>Регистрационный номер компании</strong></td><td>Номер из DBD DataWarehouse+ без лишних пробелов.</td></tr>
                  <tr><td><strong>Держатель и номер профильной лицензии</strong></td><td>Оператор тура (DOT) или заведение спа/массажа (MOPH HSS).</td></tr>
                  <tr><td><strong>Реестр, ссылка, дата проверки и видимый статус</strong></td><td>Например, DOT License Check, дата и нормальный статус (pokati) или пометка «не проверено».</td></tr>
                  <tr><td><strong>Получатель денег и основание принять платёж</strong></td><td>Совпадает ли счёт с держателем лицензии; если нет — письменное подтверждение полномочий.</td></tr>
                  <tr><td><strong>Что подтверждено и что осталось проверить</strong></td><td>Открытые вопросы, которые нужно закрыть до внесения депозита.</td></tr>
                </tbody>
              </table>
            </div>
            <p>Копируемый шаблон для заметок в телефоне:</p>
            <pre><code>{COPY_TEMPLATE}</code></pre>
            <p>Если пользуетесь ИИ, поручите ему сопоставить названия на тайском и английском, отметить расхождения и подготовить вопросы. Номера, написание имён и статус перенесите в запись после сверки с оригиналом.</p>
            <h2 id="section-5">Нужна помощь с практическим ИИ на Пхукете?</h2>
            <ul>
              <li><Link href="/phuket">Обучение и 1-on-1 / командные воркшопы AI Skill Lab на Пхукете</Link></li>
              <li><a href="https://bitevo.work/phuket-ai-workflow" target="_blank" rel="noopener">Фиксированное внедрение ИИ-процессов для бизнеса на Пхукете (от 15 000 THB)</a></li>
            </ul>
          </div>
          <p className="guideCrosslink"><Link href="/phuket">Обучение ИИ на Пхукете →</Link></p>
        </article>
      </main>
    </WorkshopEditorial>
  );
}

import type { Metadata } from "next";
import Link from "next/link";
import { WorkshopEditorial } from "@/components/workshop/WorkshopEditorial";
import { JsonLd } from "@/components/JsonLd";

const CANONICAL = "https://aiskillab.work/en/phuket-service-legality-check";
const TITLE = "Phuket Service Check with AI — AI Skill Lab · Phuket";
const DESCRIPTION = "How to check a Thai company, DOT tour or MOPH spa licence and payment recipient in Phuket before paying a deposit, with an AI verification log.";
const H1 = "How to check a service provider’s registration and licence in Phuket";
const TAGS = ["Phuket", "Vendor checks", "Thai registries", "Practical AI", "AI Skill Lab"];

const articleSchema = {
  "@context": "https://schema.org",
  "@type": "Article",
  "@id": "https://aiskillab.work/en/phuket-service-legality-check#article",
  "headline": "How to check a service provider’s registration and licence in Phuket",
  "description": "How to check a Thai company, DOT tour or MOPH spa licence and payment recipient in Phuket before paying a deposit, with an AI verification log.",
  "url": "https://aiskillab.work/en/phuket-service-legality-check",
  "mainEntityOfPage": "https://aiskillab.work/en/phuket-service-legality-check",
  "image": "https://aiskillab.work/og.png",
  "inLanguage": "en",
  "dateModified": "2026-12-22",
  "keywords": "Phuket, Vendor checks, Thai registries, Practical AI, AI Skill Lab",
  "publisher": {
    "@id": "https://aiskillab.work/#organization"
  }
};

const breadcrumbSchema = {
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "@id": "https://aiskillab.work/en/phuket-service-legality-check#breadcrumbs",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://aiskillab.work/en"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Phuket",
      "item": "https://aiskillab.work/en/phuket"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "How to check a service provider’s registration and licence in Phuket",
      "item": "https://aiskillab.work/en/phuket-service-legality-check"
    }
  ]
};

const COPY_TEMPLATE = "Phuket service check — verification log\nService and branch address: \nTrading name and contracting party: \nLegal entity in DBD / on the licence: \nCompany registration number: \nRelevant licence holder and number: \nRegister, link, date checked and displayed status: \nPayment recipient and basis for accepting payment: \nWhat has been confirmed and what remains to be checked: ";

export const metadata: Metadata = {
  title: { absolute: "Phuket Service Check with AI — AI Skill Lab · Phuket" },
  description: "How to check a Thai company, DOT tour or MOPH spa licence and payment recipient in Phuket before paying a deposit, with an AI verification log.",
  keywords: TAGS,
  alternates: { canonical: "/en/phuket-service-legality-check", languages: { ru: "/phuket-service-legality-check", en: "/en/phuket-service-legality-check" } },
  openGraph: {
    type: "article",
    siteName: "AI Skill Lab · Phuket",
    locale: "en_US",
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
    <WorkshopEditorial locale="en" alternateHref="/phuket-service-legality-check">
      <JsonLd data={articleSchema} />
      <JsonLd data={breadcrumbSchema} />
      <main id="main" className="guideMain">
        <article className="guideArticle">
          <nav className="guideBreadcrumbs" aria-label="Breadcrumbs">
            <Link href="/en">Home</Link><span> / </span><Link href="/en/phuket">Phuket</Link>
          </nav>
          <header className="guideArticleHeader">
            <span>GUIDE · AI SKILL LAB</span>
            <h1>{H1}</h1>
            <p className="guideLead">You are booking a tour departing from Chalong. The advert uses the agency’s English name, the licence photo shows a Thai company name, and the invoice names a third payment recipient. Before paying a deposit, establish three things: who you are contracting with, who holds the relevant permission, and who is authorised to receive your payment. AI can help compare names and draft questions, while final numbers always come from the official registers.</p>
            <p className="guideReviewMeta">Updated December 22, 2026 · DOT and MOPH registry reachability checked December 3, 2026 (HTTP 200) · Tags: Phuket · Vendor checks · Thai registries · Practical AI · AI Skill Lab</p>
          </header>
          <nav className="guideToc" aria-label="Contents">
            <strong>Contents</strong>
            <ol>
              <li><a href="#section-1">Establish who you are dealing with</a></li>
              <li><a href="#section-2">Choose the register for the service</a></li>
              <li><a href="#section-3">Check the payment connection</a></li>
              <li><a href="#section-4">Keep a short verification record</a></li>
              <li><a href="#section-5">Need help with practical AI in Phuket?</a></li>
            </ol>
          </nav>
          <div className="guideBody">
            <h2 id="section-1">Establish who you are dealing with</h2>
            <p>Ask for the registered name in Thai, company registration number, address where the service will be provided, and payment details. If you book through an intermediary, clarify who will actually organise the tour or provide the service. Keep the original offer and invoice so you can compare the details later.</p>
            <blockquote><p>You can send this message: “Could you send me the operator’s registered Thai name, company registration number, licence number and service address? Who will issue the receipt and receive the deposit?”</p></blockquote>
            <p>If the provider identifies a Thai legal entity, open DBD DataWarehouse+ through the Department of Business Development’s <a href="https://www.dbd.go.th/" target="_blank" rel="noopener">official website</a> or the <a href="https://datawarehouse.dbd.go.th/" target="_blank" rel="noopener">official DataWarehouse portal</a>. Search by registration number or registered Thai name. Compare the name and status with the invoice. A registered office and the actual service location are not necessarily the same; a branch may have a different address. Ask for documents linking the branch or brand to the company. A DBD record addresses company registration, not permission to provide a particular service. Registration alone does not guarantee a trustworthy provider or a safe payment. If the official search is unavailable, record the check as incomplete.</p>
            <h2 id="section-2">Choose the register for the service</h2>
            <p><strong>Tour or tour package.</strong> Visit the <a href="https://www.dot.go.th" target="_blank" rel="noopener">Department of Tourism</a> and open its <a href="https://esvcs.dot.go.th/e-service/LicenseInformationPage" target="_blank" rel="noopener">License Check</a>. Search by the operator’s name or licence number, then compare the result with your voucher. The <a href="https://region2.prd.go.th/th/content/category/detail/id/9/iid/171354" target="_blank" rel="noopener">published government instructions</a> describe the Thai status “pokati” as normal registration status; this does not establish that a particular transaction is safe. Record the date, number and displayed status. If an agency will receive the deposit, ask for written confirmation that it is authorised to accept payment for this booking.</p>
            <p><strong>Spa or wellness massage.</strong> Use the <a href="https://spa-services.hss.moph.go.th/permit/spa/establishment" target="_blank" rel="noopener">official establishment search</a> of the Department of Health Service Support, Ministry of Public Health (registry root: <a href="https://spa-services.hss.moph.go.th" target="_blank" rel="noopener">spa-services.hss.moph.go.th</a>; alternative entry point: <a href="https://hss.moph.go.th/spa-service/" target="_blank" rel="noopener">hss.moph.go.th/spa-service</a>). Enter the establishment name or permission number and compare the result with the address of the salon you intend to visit. Documents for another branch or information about an individual practitioner do not substitute for checking the establishment itself. If no record is found, use the contact channel provided by the department and record the status as unverified.</p>
            <h2 id="section-3">Check the payment connection</h2>
            <p><strong>Illustrative example.</strong> The tour operator’s licence number and Thai name match the register, but the agent asks you to send the deposit to a personal account. Record these as separate facts. Contact the operator using independently sourced contact details and ask who is authorised to receive this payment and who will issue the receipt. Keep the deposit until you receive clarification. Different names alone do not establish wrongdoing.</p>
            <p>If the official search returns no result, try the number without unnecessary spaces and the Thai spelling shown on the document. Record exactly what you searched for. If the register is unavailable, save the date of the attempt and the department’s contact details. Where a material discrepancy remains, defer the deposit until the status is clarified.</p>
            <h2 id="section-4">Keep a short verification record</h2>
            <p>Mobile-friendly verification table for recording each check before sending a deposit:</p>
            <div className="guideTableWrap">
              <table>
                <thead><tr><th>Check field</th><th>What to record</th></tr></thead>
                <tbody>
                  <tr><td><strong>Service and branch address</strong></td><td>Service description, district and actual location where it is provided.</td></tr>
                  <tr><td><strong>Trading name and contracting party</strong></td><td>Brand in the advert and the party entering the contract with you.</td></tr>
                  <tr><td><strong>Legal entity in DBD / on the licence</strong></td><td>Registered name in Thai and English.</td></tr>
                  <tr><td><strong>Company registration number</strong></td><td>Registration number from DBD DataWarehouse+ without extra spaces.</td></tr>
                  <tr><td><strong>Relevant licence holder and number</strong></td><td>Tour operator (DOT) or spa/massage establishment (MOPH HSS).</td></tr>
                  <tr><td><strong>Register, link, date checked and displayed status</strong></td><td>For example, DOT License Check, date and normal status (pokati), or unverified.</td></tr>
                  <tr><td><strong>Payment recipient and basis for accepting payment</strong></td><td>Whether the bank account matches the licence holder; otherwise written authorisation.</td></tr>
                  <tr><td><strong>What is confirmed and what remains open</strong></td><td>Unresolved discrepancies to clarify before sending a deposit.</td></tr>
                </tbody>
              </table>
            </div>
            <p>Copyable log template for phone notes:</p>
            <pre><code>{COPY_TEMPLATE}</code></pre>
            <p>If you use AI, ask it to compare Thai and English names, flag discrepancies and prepare questions. Check numbers, name spellings and statuses against the original documents before copying them into your record.</p>
            <h2 id="section-5">Need help with practical AI in Phuket?</h2>
            <ul>
              <li><Link href="/en/phuket">AI Skill Lab training, one-to-one sessions and team workshops in Phuket</Link></li>
              <li><a href="https://bitevo.work/phuket-ai-workflow" target="_blank" rel="noopener">Fixed-scope AI workflow implementation for Phuket businesses (from THB 15,000)</a></li>
            </ul>
          </div>
          <p className="guideCrosslink"><Link href="/en/phuket">Practical AI training in Phuket →</Link></p>
        </article>
      </main>
    </WorkshopEditorial>
  );
}

import type { Metadata } from "next";
import Link from "next/link";
import { LegalPage } from "@/components/LegalPage";
import { SafetyMiniCheck } from "@/components/SafetyMiniCheck";

export const metadata: Metadata = { title: { absolute: "Youth AI Safety — AI Skill Lab · Phuket" }, description: "AI Skill Lab youth safety rules: ChatGPT age requirements, adult involvement, privacy, output verification and parental controls for linked teen accounts.", alternates: { canonical: "/en/safety", languages: { ru: "/safety", en: "/en/safety" } } };

export default function SafetyPageEn() {
  return <LegalPage locale="en" path="safety" title="Youth AI safety" intro="Rules for ages 8–18: an adult stays in the loop, personal data is minimized and model outputs are verified.">
    <div className="policyCallout"><strong>Core rule</strong><p>The program does not require an independent ChatGPT account for a child under 13. If ChatGPT is used as a demonstration tool in an education context, the actual interaction with the service is conducted by an adult.</p></div>
    <h2>1. Why</h2><p>OpenAI&apos;s current guidance says ChatGPT is not meant for children under 13; users ages 13–18 need permission from a parent or legal guardian. For education use with a child under 13, OpenAI says the actual interaction with ChatGPT must be conducted by an adult.</p>
    <p data-policy-verified="2026-12-22"><a className="inlineExternal" href="https://help.openai.com/en/articles/8313401" target="_blank" rel="noreferrer">Official OpenAI guidance ↗</a> · verified December 22, 2026</p>
    <h2>2. We do not depend on one provider</h2><p>The course teaches transferable skills: defining a task, giving context, comparing sources, checking output and understanding model limits. If a tool is not age-appropriate, it is replaced with an adult-led demonstration or another suitable approach.</p>
    <h2>3. Adult contact only</h2><p>Applications, scheduling, payment and organizational communication go through an adult. The public application form uses an adult contact; we do not ask a child to provide their own phone number, email or messenger account.</p>
    <h2>4. Privacy in assignments</h2><p>We avoid home addresses, identity documents, passwords, private conversations, medical information and other unnecessary personal data. Photos, files and school materials are used only when genuinely needed. <Link href="/en/certificate"><u>How project completion is recorded</u></Link>.</p>
    <h2>5. Verification</h2><p>AI can be wrong while sounding confident. Learners practice separating claims from assumptions, finding sources, comparing evidence and correcting the output.</p>
    <h2>6. Authorship and school rules</h2><p>AI is an assistant, not a hidden substitute for the learner&apos;s work. The learner should be able to explain their contribution and follow the rules of their school or teacher.</p>
    <h2>7. Parent controls</h2><p>A parent can identify tools, content types or topics that are off-limits. For younger learners, the final project and home practice are framed so the adult can understand how AI is being used.</p>
    <h2>8. ChatGPT parental controls for teens</h2><p>For linked teen accounts, OpenAI offers parental controls that can manage selected settings, study hours, quiet hours and limited safety notifications. These controls do not give a parent access to the teen&apos;s conversations and are not real-time conversation monitoring.</p><p><a className="inlineExternal" href="https://help.openai.com/en/articles/12315553-parental-controls-on-chatgpt-faq/" title="https://help.openai.com/en/articles/12315553-managing-parental-controls-in-chatgpt" target="_blank" rel="noreferrer">Parental controls in ChatGPT ↗</a></p>
    <SafetyMiniCheck locale="en" />
    <p className="legalCrosslink"><Link href="/en/guides/ai-safety-for-kids">Parent checklist: age rules, data, parental controls →</Link></p>
    <p className="legalCrosslink">See also: <Link href="/en/privacy">Privacy</Link> · <Link href="/en/terms">Learning terms</Link>.</p>
  </LegalPage>;
}

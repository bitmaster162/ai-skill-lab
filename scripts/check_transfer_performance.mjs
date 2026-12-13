#!/usr/bin/env node
import fs from 'node:fs';
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';
import { isVerifiedMethodLineage } from './seo_method_static_node_gate_r1.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const LIVE = path.join(ROOT, 'deploy', 'live');
const LIVE_ROOT = path.resolve(LIVE);
const LIVE_PREFIX = LIVE_ROOT + path.sep;
const manifest = JSON.parse(fs.readFileSync(path.join(LIVE, '_release.json'), 'utf8'));
const release = manifest.release_id;
const methodVerified = isVerifiedMethodLineage(ROOT);
const lt10 = typeof release === 'string' && release.startsWith('AISL_LT10_CLOSED_PREVIEW_');
if (lt10) {
  const proof = spawnSync('python', ['-B', '-c',
    "import sys; from pathlib import Path; sys.path.insert(0,'scripts'); from lt10_performance import verify; verify(Path.cwd())"
  ], { cwd: ROOT, encoding: 'utf8', timeout: 80000 });
  if (proof.error || proof.status !== 0) throw new Error('LT10_TRANSFER_DENY exact performance proof');
  const profile = fs.readFileSync(path.join(ROOT, 'data/phuket_universe_u3_e38_r7b_profile.json'));
  if (createHash('sha256').update(profile).digest('hex') !== '4bb0b241618a3d75aee2de39ffd1771279e4d13399e00af2fa45661e57b26d39') {
    throw new Error('LT10_TRANSFER_DENY profile digest');
  }
}
const U3_R7B = methodVerified || lt10 || release === 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015';
const U3_R7 = U3_R7B || release === 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015';
const MAX_HTML_BR = U3_R7 ? 10 * 1024 : ['N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'].includes(release) ? 10 * 1024 : ['E2_GUIDES_R1', 'R154_E1_5_METADATA', 'R155_E1_6_MOBILE_HEADER', 'R156_I1_2_INDEXNOW', 'R157_I1_3_INDEXABILITY', 'R158_F1_2_MATCHER_V2', 'R160_F1_2_PRIVACY_DISCLOSURE'].includes(release) ? 15 * 512 : 7 * 1024;
const U2_R6 = release === 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014';
const U1_R5 = release === 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014';
const U1_R3 = U3_R7 || U2_R6 || U1_R5 || release === 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014';
const U1_PROFILES = U1_R3 ? JSON.parse(fs.readFileSync(path.join(ROOT, U3_R7B ? 'data/phuket_universe_u3_e38_r7b_profile.json' : U3_R7 ? 'data/phuket_universe_u3_e38_r7_profile.json' : U2_R6 ? 'data/phuket_housing_r6_profile.json' : U1_R5 ? 'data/phuket_universe_agency_terms_r5_profile.json' : 'data/phuket_universe_u1_static_r3_profile.json'), 'utf8')).transfer_profiles : {};
const MAX_CSS_BR = 8 * 1024;
const MAX_SHARED_JS_BR = U3_R7 ? 1344 : ['E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'].includes(release) ? 1344 : ["E3_8_LEAD_EVENTS_R1","E3_1_RU_SEO_R1","E3_3_H1_ACTION_R1","E3_2_RU_GLOSSARY_R1","E3_4_AI_SAFETY_AUDIENCE_R1","E3_5_HEADING_STRUCTURE_R1","E3_6_WORKSHOP_HERO_PANEL_R1","T1_6F2_ADULT_FIRST_TASKS_R1", 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'].includes(release) ? 1088 : 1 * 1024;
const MAX_FIRST_VIEW_BR = U3_R7 ? 19456 : ['N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'].includes(release) ? 18 * 1024 : 16 * 1024;
const MAX_FIRST_VIEW_GZIP = U3_R7 ? 23040 : ['E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'].includes(release) ? 21760 : ["E3_8_LEAD_EVENTS_R1","E3_1_RU_SEO_R1","E3_3_H1_ACTION_R1","E3_2_RU_GLOSSARY_R1","E3_4_AI_SAFETY_AUDIENCE_R1","E3_5_HEADING_STRUCTURE_R1","E3_6_WORKSHOP_HERO_PANEL_R1","T1_6F2_ADULT_FIRST_TASKS_R1", 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014'].includes(release) ? 21632 : ['N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1'].includes(release) ? 21 * 1024 : 20 * 1024;
const MAX_PRELOAD_FONT_BYTES = 84 * 1024;
const MAX_FIRST_VIEW_WITH_FONTS = 100 * 1024;
const IMPORT_RE = /@import\s+(?:url\()?[\"']?([^\"')\s;]+)/gi;
const LINK_RE = /<link\b[^>]*>/gi;
const SCRIPT_RE = /<script\b[^>]*>/gi;
const VERCEL_MANAGED_ANALYTICS = '/_vercel/insights/script.js';

const br = (buf) => zlib.brotliCompressSync(buf, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 11 } }).length;
const gz = (buf) => zlib.gzipSync(buf, { level: 9 }).length;
const walk = (dir) => fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
  const p = path.join(dir, e.name);
  return e.isDirectory() ? walk(p) : [p];
});
const sum = (items, fn) => items.reduce((n, item) => n + fn(item.buf), 0);

function attr(tag, name) {
  const quoted = tag.match(new RegExp(`\\b${name}\\s*=\\s*([\"'])(.*?)\\1`, 'i'));
  if (quoted) return quoted[2];
  const bare = tag.match(new RegExp(`\\b${name}\\s*=\\s*([^\\s>]+)`, 'i'));
  return bare ? bare[1] : null;
}

function localAsset(raw, fromFile, kind) {
  const clean = raw.split(/[?#]/, 1)[0];
  if (!clean) throw new Error(`${kind}: empty asset reference in ${path.relative(LIVE, fromFile)}`);
  if (/^[a-z][a-z0-9+.-]*:|^\/\//i.test(clean)) {
    throw new Error(`${kind}: external asset ${raw} in ${path.relative(LIVE, fromFile)}`);
  }
  const full = path.resolve(clean.startsWith('/') ? path.join(LIVE, clean.slice(1)) : path.resolve(path.dirname(fromFile), clean));
  if (full !== LIVE_ROOT && !full.startsWith(LIVE_PREFIX)) {
    throw new Error(`${kind}: asset escapes deploy/live ${raw} in ${path.relative(LIVE, fromFile)}`);
  }
  if (!fs.existsSync(full) || !fs.statSync(full).isFile()) {
    throw new Error(`${kind}: missing asset ${raw} in ${path.relative(LIVE, fromFile)}`);
  }
  return full;
}

function cssGraph(entry, seen = new Set()) {
  const full = path.resolve(entry);
  if (seen.has(full)) return [];
  if (full !== LIVE_ROOT && !full.startsWith(LIVE_PREFIX)) throw new Error(`invalid CSS import ${full}`);
  if (!fs.existsSync(full) || !fs.statSync(full).isFile()) throw new Error(`missing CSS import ${full}`);
  seen.add(full);
  const buf = fs.readFileSync(full);
  const text = buf.toString('utf8');
  const out = [{ path: full, buf }];
  IMPORT_RE.lastIndex = 0;
  for (let m; (m = IMPORT_RE.exec(text)); ) {
    const target = localAsset(m[1], full, 'css-import');
    out.push(...cssGraph(target, seen));
  }
  return out;
}

function pageAssets(page, html, visited = new Set([page])) {
  const cssEntries = [];
  const fontEntries = [];
  LINK_RE.lastIndex = 0;
  for (let m; (m = LINK_RE.exec(html)); ) {
    const rel = (attr(m[0], 'rel') || '').toLowerCase().split(/\s+/).filter(Boolean);
    const href = attr(m[0], 'href');
    if (rel.includes('stylesheet') && href) cssEntries.push(localAsset(href, page, 'stylesheet'));
    else if (rel.includes('preload') && (attr(m[0], 'as') || '').toLowerCase() === 'font' && href) fontEntries.push(localAsset(href, page, 'font-preload'));
  }

  const cssSeen = new Set();
  const css = [];
  for (const entry of cssEntries) css.push(...cssGraph(entry, cssSeen));

  const jsSeen = new Set();
  const js = [];
  SCRIPT_RE.lastIndex = 0;
  for (let m; (m = SCRIPT_RE.exec(html)); ) {
    const src = attr(m[0], 'src');
    if (!src) continue;
    if (src.split(/[?#]/, 1)[0] === VERCEL_MANAGED_ANALYTICS) continue;
    const full = localAsset(src, page, 'script');
    if (jsSeen.has(full)) continue;
    jsSeen.add(full);
    js.push({ path: full, buf: fs.readFileSync(full) });
  }
  const fontSeen = new Set();
  const fonts = [];
  for (const full of fontEntries) {
    if (fontSeen.has(full)) continue;
    fontSeen.add(full);
    fonts.push({ path: full, buf: fs.readFileSync(full) });
  }
  const documents = [];
  for (const match of html.matchAll(/<iframe\b[^>]*>/gi)) {
    const src = attr(match[0], 'src');
    if (!src) continue;
    const file = localAsset(src, page, 'iframe');
    // The cold-load budget excludes a lazy document placed after the footer.
    const lazy = (attr(match[0], 'loading') || '').toLowerCase() === 'lazy';
    if (lazy && html.lastIndexOf('</footer>', match.index) !== -1) continue;
    if (visited.has(file)) continue;
    visited.add(file);
    const buf = fs.readFileSync(file);
    documents.push({ path: file, buf });
    const child = pageAssets(file, buf.toString('utf8'), visited);
    documents.push(...child.documents);
    css.push(...child.css);
    js.push(...child.js);
    fonts.push(...child.fonts);
  }
  const unique = (assets) => [...new Map(assets.map(item => [item.path, item])).values()];
  return { css: unique(css), js: unique(js), fonts: unique(fonts), documents };
}

const errors = [];
let checks = 0;
const sharedLab = fs.readFileSync(path.join(LIVE, 'lab-command.js'));
const sharedLabBr = br(sharedLab);
checks++;
if (sharedLabBr > MAX_SHARED_JS_BR) errors.push(`lab-command.js brotli ${sharedLabBr} > ${MAX_SHARED_JS_BR}`);

let largestHtmlBr = { bytes: 0, route: '' };
let largestCssBr = { bytes: 0, route: '', files: 0 };
let largestJsBr = { bytes: 0, route: '', files: 0 };
let worstBr = { bytes: 0, route: '' };
let worstGz = { bytes: 0, route: '' };
let worstWithFonts = { bytes: 0, route: '', fontBytes: 0 };
const pages = walk(LIVE).filter((p) => p.endsWith('.html')).sort();
const expectedR3Pages = (methodVerified || lt10) ? manifest.files.filter(row => row.path.endsWith(".html")).length : 57;
if (U1_R3 && pages.length !== expectedR3Pages) errors.push("R3 HTML inventory must be " + expectedR3Pages);
if (release === 'T1_6F2_ADULT_FIRST_TASKS_R1' && pages.length !== 55) errors.push('F2 future HTML surfaces ' + pages.length + ' != 55');

for (const page of pages) {
  const rel = path.relative(LIVE, page).replaceAll('\\', '/');
  const htmlBuf = fs.readFileSync(page);
  const html = htmlBuf.toString('utf8');
  const { css, js, fonts, documents } = pageAssets(page, html);
  const htmlBr = br(htmlBuf);
  const htmlGz = gz(htmlBuf);
  const cssBr = sum(css, br);
  const cssGz = sum(css, gz);
  const jsBr = sum(js, br);
  const jsGz = sum(js, gz);
  const fontBytes = fonts.reduce((n, item) => n + item.buf.length, 0);
  const firstBr = htmlBr + cssBr + jsBr + sum(documents, br);
  const firstGz = htmlGz + cssGz + jsGz + sum(documents, gz);
  const firstWithFonts = firstBr + fontBytes;
  const u1 = U1_R3 && ["phuket-universe.html", "en/phuket-universe.html"].includes(rel) ? U1_PROFILES[rel] : null;
  if (U1_R3 && ["phuket-universe.html", "en/phuket-universe.html"].includes(rel) && !u1) throw new Error("U1 transfer profile missing");
  if (u1 && JSON.stringify(fonts.map(f => path.basename(f.path)).sort()) !== JSON.stringify([...u1.fonts].sort())) errors.push(rel + ": unexpected U1 font preload set");

  checks++; if (fonts.length !== (u1 ? u1.fonts.length : 2)) errors.push(rel + ': font preloads ' + fonts.length + ' != 2');
  checks++; if (fontBytes > (u1 ? u1.font_bytes : MAX_PRELOAD_FONT_BYTES)) errors.push(rel + ': preload font bytes ' + fontBytes + ' > ' + MAX_PRELOAD_FONT_BYTES);
  checks++; if (firstWithFonts > (u1 ? u1.first_with_fonts_max : MAX_FIRST_VIEW_WITH_FONTS)) errors.push(rel + ': first-view with fonts ' + firstWithFonts + ' > ' + MAX_FIRST_VIEW_WITH_FONTS);
  checks++; if (htmlBr > MAX_HTML_BR) errors.push(`${rel}: HTML brotli ${htmlBr} > ${MAX_HTML_BR}`);
  checks++; if (cssBr > (u1 ? u1.css_br_max : MAX_CSS_BR)) errors.push(`${rel}: CSS brotli ${cssBr} > ${MAX_CSS_BR}`);
  checks++; if (firstBr > (u1 ? u1.first_br_max : MAX_FIRST_VIEW_BR)) errors.push(`${rel}: first-view brotli ${firstBr} > ${MAX_FIRST_VIEW_BR}`);
  checks++; if (firstGz > (u1 ? u1.first_gzip_max : MAX_FIRST_VIEW_GZIP)) errors.push(`${rel}: first-view gzip ${firstGz} > ${MAX_FIRST_VIEW_GZIP}`);

  if (htmlBr > largestHtmlBr.bytes) largestHtmlBr = { bytes: htmlBr, route: rel };
  if (cssBr > largestCssBr.bytes) largestCssBr = { bytes: cssBr, route: rel, files: css.length };
  if (jsBr > largestJsBr.bytes) largestJsBr = { bytes: jsBr, route: rel, files: js.length };
  if (firstBr > worstBr.bytes) worstBr = { bytes: firstBr, route: rel };
  if (firstGz > worstGz.bytes) worstGz = { bytes: firstGz, route: rel };
  if (firstWithFonts > worstWithFonts.bytes) worstWithFonts = { bytes: firstWithFonts, route: rel, fontBytes };
}

console.log(`transfer_performance_checks=${checks} pages=${pages.length} shared_lab_br=${sharedLabBr}`);
console.log(`largest_html_br=${largestHtmlBr.bytes} route=${largestHtmlBr.route} budget=${MAX_HTML_BR}`);
console.log(`largest_css_br=${largestCssBr.bytes} route=${largestCssBr.route} files=${largestCssBr.files} budget=${U1_PROFILES[largestCssBr.route]?.css_br_max ?? MAX_CSS_BR}`);
console.log(`largest_js_br=${largestJsBr.bytes} route=${largestJsBr.route} files=${largestJsBr.files}`);
console.log(`worst_first_view_br=${worstBr.bytes} route=${worstBr.route} budget=${MAX_FIRST_VIEW_BR}`);
console.log(`worst_first_view_gzip=${worstGz.bytes} route=${worstGz.route} budget=${MAX_FIRST_VIEW_GZIP}`);
console.log('worst_first_view_with_fonts=' + worstWithFonts.bytes + ' route=' + worstWithFonts.route + ' font_bytes=' + worstWithFonts.fontBytes + ' budget=' + (U1_PROFILES[worstWithFonts.route]?.first_with_fonts_max ?? MAX_FIRST_VIEW_WITH_FONTS));
if (errors.length) {
  console.log('TRANSFER_PERFORMANCE_FAIL');
  for (const error of errors) console.log('-', error);
  process.exit(1);
}
console.log('TRANSFER_PERFORMANCE_PASS');

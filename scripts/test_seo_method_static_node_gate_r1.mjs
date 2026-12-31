// Negative fixtures are in-memory; no static release files are modified.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { isVerifiedMethodLineage, isVerifiedSeoMethodRelease, EXACT_MANIFEST_SHA256, EXACT_RELEASE_ID } from './seo_method_static_node_gate_r1.mjs';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const live = fs.readFileSync(path.join(root, 'deploy/live/_release.json'));
const r3 = 'AISL_ADULT_GA4_OPT_IN_R3_20261121';
const child = 'AISL_ADULT_GUIDE_DONORS_R1_20261121';
const liveId = JSON.parse(live).release_id;
const inherited = [r3, child, 'AISL_DIAGNOSTIC_INTENT_R1_20261121', 'AISL_DIAGNOSTIC_INTENT_R2_20261121', 'AISL_SITEMAP_ROUTE_DATES_R1_20261122',
        'AISL_CERTIFICATE_DONORS_R2_20261122', 'AISL_TELEGRAM_CARD_R1_20261122', 'AISL_UNIVERSE_EN_HOME_R1_20261122',
        'AISL_RESTORED_GUIDES_R1_20261122', 'AISL_R711_AHREFS_SAFETY_R1_20261222',
        'AISL_MOBILE_LANG_FOCUS_A11Y_R1_20261229', 'AISL_TURNSTILE_ANTISPAM_R1_20261231_DRAFT',
        'AISL_TURNSTILE_ANTISPAM_R2_20270101_RC1'].includes(liveId);
const original = inherited ? fs.readFileSync(path.join(root, 'docs/release-candidates/seo-method-r1-20261121/manifest.json')) : live;
const o = JSON.parse(original);
assert.equal(o.release_id, EXACT_RELEASE_ID);
assert.equal(isVerifiedSeoMethodRelease(root), !inherited);
if (inherited) {
  assert.throws(() => isVerifiedSeoMethodRelease(root, original), /STATIC_PROOF/);
  assert.equal(isVerifiedMethodLineage(root, live), true);
  const wrongGeneration = Buffer.from(live.toString('utf8').replace(liveId, liveId === child ? r3 : child));
  assert.throws(() => isVerifiedMethodLineage(root, wrongGeneration), /EXACT_PROOF/);
  assert.throws(() => isVerifiedMethodLineage(root, Buffer.concat([live, Buffer.from(' ')])), /EXACT_PROOF/);
}
const wrongHash = Buffer.concat([original, Buffer.from(' ')]);
assert.throws(() => isVerifiedSeoMethodRelease(root, wrongHash), /EXACT_MANIFEST/);
assert.throws(() => isVerifiedSeoMethodRelease(root, Buffer.from('{')), /_JSON/);
assert.throws(() => isVerifiedSeoMethodRelease(root, ''), /NON_BYTES/);
assert.equal(isVerifiedSeoMethodRelease(root, Buffer.from(JSON.stringify({ release_id:'UNRECOGNIZED' }))), false);
const replaced = Buffer.from(original.toString('utf8').replace(EXACT_RELEASE_ID, 'AISL_SEO_METHOD_R1_DRAFT_MUTATED'));
assert.throws(() => isVerifiedSeoMethodRelease(root, replaced), /EXACT_MANIFEST/);
assert.equal(EXACT_MANIFEST_SHA256.length,64);
console.log('SEO_METHOD_NODE_GATE_PASS exact_static_sha=1 manifest_tamper_denied=4 unknown_release_ignored=1 production_authority=DENY');

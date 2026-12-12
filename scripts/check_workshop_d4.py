#!/usr/bin/env python3
import phuket_release_profile as u1
from guide_route_admission import admitted_route_count, require_public_html
from pathlib import Path
from urllib.parse import urlsplit
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1];LIVE=ROOT/'deploy/live';errors=[];checks=0
ROUTES=['parents','curriculum','phuket','studio','build','matcher','challenge','proof','projects']
TARGET=[r+'.html' for r in ROUTES]+['en/'+r+'.html' for r in ROUTES]
def source_path(rel):
 grouped=(ROOT/'app'/'(ru)'/'layout.tsx').exists() and (ROOT/'app'/'(en)'/'layout.tsx').exists()
 if not grouped or not rel.startswith('app/') or not rel.endswith('page.tsx'):return ROOT/rel
 if rel.startswith('app/en/'):return ROOT/('app/(en)/en/'+rel.removeprefix('app/en/'))
 return ROOT/('app/(ru)/'+rel.removeprefix('app/'))
PROTECTED={
'data/commercial_facts.json':'f747296d269fd57940e24a22e7d08f988ede5e43460549afdb39e3ef5857fc77','README.md':'10c11d027870ef87f8a384409207ad8c928c08e168401e35e467637115d52d55','app/sitemap.ts':'612cf6960059a719cfba459c54bbd54fab38711bca3f43875edc8a42ff43509d','deploy/live/sitemap.xml':'13bd4157b2ec5b88ae4f1fb2c361a79614a0c10bf4cc2008c9bd056cd4ff75fe','deploy/live/llms.txt':'b581164e977efe097589024dec3ff95265835b0ae8df216e3dd7494c62b3e1f4','deploy/live/robots.txt':'e4b9d3404c59d087f4cfbcc147771ffbc2d9cdfa9a457937c3cbeaff87ec418c','deploy/live/vercel.json':'b3384aa20e38e505f0a210289227f83a658055af6a8373a889c5bec4f1430dcc','deploy/live/lab-command.js':'16835b5e85db24ef8f97eb2efa2b408221c725bd9334dee940723e3d816a7702','deploy/live/project-filter.js':'9ffbc90afc98556eb1539629ede2876362e2a00f2b84fe20df315fc09997dc28',
'components/ProgramMatcher.tsx':'28ad6aa4f8f9c662a2da491327eca3ca5eff95a539c0916509d0ad4f6b2561d2','components/SystemChallenge.tsx':'953826dad2ffe1ddfe16887d84aec19cd1dd24521a2a1b03592d7741a92de2b4','components/ProofLab.tsx':'ed01fbf773b423f26afe20ba4358fc1991be8968b84c756bb5203f6399169469','components/BriefCompiler.tsx':'156478fa6e9b38af1b2df7b97f460cbeaedb06e28215d7da03d9849db52da89d','components/ProjectStudio.tsx':'68b3fb0d29b584470046e7d742ef6a71f3089f85f5a424fc747c4df30d1bb8b1','components/SkillGraph.tsx':'9145c854d743820752e1b423a2e4f485966c974c0f2e9756f0e6ace32cbf953f','components/Header.tsx':'589c9e9223162fe1f280fb3f49c9a5bf18eca74279de3607f8398d1371fcfec6','components/Footer.tsx':'1f544c0ca63e2b0e1b2309761f9edb38fd292c747279bc8cd5f16f5988a9bb35','components/LabCommand.tsx':'0f9cccaea8dd1d8a1fb2be28aa125f66ec97fe49f83f641fa898afad878ac57a','components/workshop/WorkshopShell.tsx':'24a9fa79c55d5ebfcce38d2e3c16e6aab566fcfc214a773747e5230d1a79c61c'}
def require(c,m):
 global checks;checks+=1
 if not c:errors.append(m)
def read(rel):return source_path(rel).read_text(encoding='utf-8')
def sha(rel):return hashlib.sha256(source_path(rel).read_bytes()).hexdigest()
manifest=json.loads(read('deploy/live/_release.json'));release=manifest.get('release_id')
from seo_method_static_release_profile_r1 import inherited_gate_family
from guide_route_admission import LT10_RELEASE_ID, LT10_MANIFEST_SHA256
lt10 = release == LT10_RELEASE_ID
if lt10:
 from lt10_performance import verify as verify_lt10
 from check_search_metadata import LT10_METADATA_PARENT, verified_lt10_metadata_parent
 from restored_guides_release import NEW_ROUTES
 import subprocess
 lt10_limit = verify_lt10(ROOT) + 121388
 lt10_reviewed_dates = verified_lt10_metadata_parent()
 release = 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'
else:
 release=inherited_gate_family(release)
import site_a1_a2_r2_successor as site_a2_gate
import site_a2_d4_successor as site_a2_d4
site_a2_mode = site_a2_gate.active()
R102_PROTECTED_OVERRIDES={
'README.md':'53e1deb7042b138a1f8548f41ef4e8005d8f2c557f8b1087d097634072737bd7',
'deploy/live/sitemap.xml':'81f4f83bce0b84ac79e4c7f0a8913c2b0f6a532d057771a3b802f46c0c2a2486',
'deploy/live/llms.txt':'dfb1f672dd46713ae7e9fd696223a57042dc56eaee0774be3a0323c75fa28042',
'deploy/live/robots.txt':'332cbcca130fa5d82115641450e6b05b939f5a02243a141c7795281b5286af88',
'deploy/live/vercel.json':'fb878a7891f9d5a8d60223ac6ff72a7a3977fafacafa977a32ffc73b4057b19d',
}
R103_PROTECTED_OVERRIDES={
'README.md':'da13c9fe649f2a2f6b9a4a31d178c2d77f0c5c0f34c79bfb6113152cceaf9f0f',
'deploy/live/vercel.json':'96c9a11a515a00ae45ff61baa88ac7dd51291b3aaf058166a6ea8a0ec2736919',
}
R109D_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'9f8fcc3e5970b44f1fdb0aadfaad31fbf0109624f176b3fbcd9b57bb02e2a6c3',
}
R109F_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'c65f4ad6c49ee7e40b7f2eff9fcb96cfb69893222e179148218e408df260e0ac',
}
R110C_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'0cc0517ab4581253c944148a5f6573353ed9159db030fa864fdaee408aca2316',
}
R111B_PROTECTED_OVERRIDES={
'components/workshop/WorkshopShell.tsx':'ec60729cf919f2a343089db39d7e60385e7531c07dca2ebfa87af0c81e63b04c',
}
R111D_PROTECTED_OVERRIDES={
'app/sitemap.ts':'05d7359e632e82c93fdc4aa45aba452a02f665508e061a74d45b45a81127322b',
'deploy/live/sitemap.xml':'094adc77931971aaacf7fea64fb6d04f5220b11b5b38762a55d9656af60ec9cf',
}
R112_PROTECTED_OVERRIDES={
'components/LabCommand.tsx':'df86be0e2d04607b556e3295d3c3a38d46f58f8afae5a78025ba086188b21fb0',
'deploy/live/lab-command.js':'b2fd0fb60a8801e25b032c98c6add5137d12cfc73f24b70a32e407a6c08357c1',
}
R117_PROTECTED_OVERRIDES={
'components/ProgramMatcher.tsx':'6dd5749560e13dcb32847117435f1f9c07f2212373f7494fb1e869b0f0a9c947',
}
R121_PROTECTED_OVERRIDES={
'app/sitemap.ts':'4a38a7f87e2c81194b24467878903fc83a33521db313902c222bc53802cf52c3',
'deploy/live/sitemap.xml':'c6090e1980b6dc31b71eff57013ee67dec109089ba71859e3b83e8f30bb9f214',
}
R142_PROTECTED_OVERRIDES={
'app/sitemap.ts':'2f175bab35aeca4d997b4c5d7ff64e6002355f9bef3c0b5dc111ed22ff9c69df',
'deploy/live/sitemap.xml':'b32fa651933b895f43627be9dd9f83a39b1f118642b7ed92bbb700eaf74d1c6a',
'components/workshop/WorkshopShell.tsx':'74b1f9d11cec16ac91080152294123823ddb08b5d249c166dd2055d0685d4c02',
}
R143_PROTECTED_OVERRIDES={
'app/sitemap.ts':'2f175bab35aeca4d997b4c5d7ff64e6002355f9bef3c0b5dc111ed22ff9c69df',
'deploy/live/sitemap.xml':'b32fa651933b895f43627be9dd9f83a39b1f118642b7ed92bbb700eaf74d1c6a',
'deploy/live/vercel.json':'6a0f935f41d4994fbd37227a8acd1824368b8da163358826ef9f2fe0631d8ba4',
'components/LabCommand.tsx':'d08825bd3ae156655967597c599f4450e9665d72b3606b27f8e9f5cbba86a422',
'components/workshop/WorkshopShell.tsx':'74b1f9d11cec16ac91080152294123823ddb08b5d249c166dd2055d0685d4c02',
}
R144_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'65120a23604e13b4098e52c4858dbd7623fb920a4a54ee8e8999a37a74299bff',
}
R145_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'1dce71e973bd07ad20b64135af865d4ab0a67bf9791d996c60207cbdc4370f51',
}
R152_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'f9b5db4ed3ef0b99364611a421316ddc8fb62178c5af4cb89d268cfe25886d0f',
}
R153_PROTECTED_OVERRIDES={
'components/ProgramMatcher.tsx':'bb7e37db43a276489d9c14c11c5544adbbffc0120b6354b388158acc20d5a091',
'deploy/live/lab-command.js':'f03dbb9216f4f8aa29573a9aac583fb85b9f1be60ea46258848493ad35f54423',
}
R154_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'b97ef9fa9d687cef5b309ca281ab917350ce639a2bab2575a99114c0c777e44e',
'components/workshop/WorkshopShell.tsx':'64df8dfb1d4a0d36326faaa029480bb5d395d3571c17713ccb0e740118bc2578',
}
R155_PROTECTED_OVERRIDES={
'components/workshop/WorkshopShell.tsx':'2f290f63219ae1957b421230bc796f9ba5542505df02a0742388abef95a179d1',
}

R157_PROTECTED_OVERRIDES={
'components/workshop/WorkshopShell.tsx':'d6f0f073f10bf8d8a8e712a2c00cfaa3a4af4e6e659ad1a5cad3955bafca4201',
}
R158_PROTECTED_OVERRIDES={
'deploy/live/vercel.json':'213d5b08882963d91b2de138cd62503be8ae26017a5db3d03e4c8a923d032a8b',
'components/ProgramMatcher.tsx':'cedeae1b06ddf0db3ff4dd840f9cf8a31cf13cfa9c7f45e864bbef7b071ef8a3',
}
R160_PROTECTED_OVERRIDES={
'app/sitemap.ts':'b268886aeda1998f64283d3bf9622ec141d10525e8312a2c9f0a03f05611f4f8',
'deploy/live/sitemap.xml':'2d1c7e28a1001897199507f55b05dc0730b92c7792d1390de5c55837b9cf5aa0',
}
E2_PROTECTED_SNAPSHOT={'data/commercial_facts.json': 'f747296d269fd57940e24a22e7d08f988ede5e43460549afdb39e3ef5857fc77', 'README.md': '82bf058657e4340d39de967d702d44dda8bd7428eb00841ed3a7018ea0627a2c', 'app/sitemap.ts': 'ce839596a3f6b78b446655220d45378b1a4fb6cf3e97d26ac3ef9107ffe9f4c0', 'deploy/live/sitemap.xml': 'c9fb7cc88ac4ced17d47d3320f42ba1d09e346be968fc0cfa000f0709a54aad2', 'deploy/live/llms.txt': '265495c825e89d90164606c095acd5117957d07abb76f14459d95238547492de', 'deploy/live/robots.txt': '332cbcca130fa5d82115641450e6b05b939f5a02243a141c7795281b5286af88', 'deploy/live/vercel.json': '96c4cd7c79ed630c30a6cd892646853e8ac0321d502d996fb3c9fe4e5b9ad0fd', 'deploy/live/lab-command.js': 'f03dbb9216f4f8aa29573a9aac583fb85b9f1be60ea46258848493ad35f54423', 'deploy/live/project-filter.js': '9ffbc90afc98556eb1539629ede2876362e2a00f2b84fe20df315fc09997dc28', 'components/ProgramMatcher.tsx': 'cedeae1b06ddf0db3ff4dd840f9cf8a31cf13cfa9c7f45e864bbef7b071ef8a3', 'components/SystemChallenge.tsx': '953826dad2ffe1ddfe16887d84aec19cd1dd24521a2a1b03592d7741a92de2b4', 'components/ProofLab.tsx': 'ed01fbf773b423f26afe20ba4358fc1991be8968b84c756bb5203f6399169469', 'components/BriefCompiler.tsx': '156478fa6e9b38af1b2df7b97f460cbeaedb06e28215d7da03d9849db52da89d', 'components/ProjectStudio.tsx': '68b3fb0d29b584470046e7d742ef6a71f3089f85f5a424fc747c4df30d1bb8b1', 'components/SkillGraph.tsx': '9145c854d743820752e1b423a2e4f485966c974c0f2e9756f0e6ace32cbf953f', 'components/Header.tsx': '589c9e9223162fe1f280fb3f49c9a5bf18eca74279de3607f8398d1371fcfec6', 'components/Footer.tsx': '1f544c0ca63e2b0e1b2309761f9edb38fd292c747279bc8cd5f16f5988a9bb35', 'components/LabCommand.tsx': 'd08825bd3ae156655967597c599f4450e9665d72b3606b27f8e9f5cbba86a422', 'components/workshop/WorkshopShell.tsx': '9b56e1708f1fea776ea5c237b601a14d7cb2f7fa27cd98fc11443fbff4f939c5'}
R149_PROTECTED_OVERRIDES={
'app/sitemap.ts':'baf4a99c4d3bcdfb8ad6da437d2fb8d022a208347d82cd7c97ddc4b077c639f9',
'deploy/live/sitemap.xml':'628266e115373a0ef4cb8ef3dd78a9c1162542ff8ce19fdfbcf05cdfe41f6878',
'components/workshop/WorkshopShell.tsx':'466962e2e067081e443f017c63687faafbf4d45589c55999bff9820dbb6a9edb',
}
R140_SOURCE_ONLY_PROTECTED_OVERRIDES={
'README.md':'96b922598c14e0ed3ae0c4e38c51d77b3657320e8a11a9c59f968a274bb54a42',
}
protected=dict(PROTECTED)
if release in {'R102_D7_CUSTOM_DOMAIN_CANONICAL','R103_D8_LEGACY_PUBLIC_HOST_REDIRECT','R109A_CRITICAL_VISUAL_FIX','R109A_REVIEW_REPAIR','R109D_404_LEGACY_HOST','R109B_TRUTH_FORM_ALIGNMENT','R109E_GLYPH_SPACING_VISUAL','R109F_STRUCTURED_DATA','R110A_OPERATOR_LEAD_INBOX','R110B_LEAD_TELEGRAM_NOTIFICATION','R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R102_PROTECTED_OVERRIDES)
if release in {'R103_D8_LEGACY_PUBLIC_HOST_REDIRECT','R109A_CRITICAL_VISUAL_FIX','R109A_REVIEW_REPAIR','R109D_404_LEGACY_HOST','R109B_TRUTH_FORM_ALIGNMENT','R109E_GLYPH_SPACING_VISUAL','R109F_STRUCTURED_DATA','R110A_OPERATOR_LEAD_INBOX','R110B_LEAD_TELEGRAM_NOTIFICATION','R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R103_PROTECTED_OVERRIDES)
if release in {'R109D_404_LEGACY_HOST','R109B_TRUTH_FORM_ALIGNMENT','R109E_GLYPH_SPACING_VISUAL','R109F_STRUCTURED_DATA','R110A_OPERATOR_LEAD_INBOX','R110B_LEAD_TELEGRAM_NOTIFICATION','R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R109D_PROTECTED_OVERRIDES)
if release in {'R109F_STRUCTURED_DATA','R110A_OPERATOR_LEAD_INBOX','R110B_LEAD_TELEGRAM_NOTIFICATION','R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R109F_PROTECTED_OVERRIDES)
if release in {'R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R110C_PROTECTED_OVERRIDES)
if release in {'R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R111B_PROTECTED_OVERRIDES)
if release in {'R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R111D_PROTECTED_OVERRIDES)
if release in {'R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R112_PROTECTED_OVERRIDES)
if release in {'R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R117_PROTECTED_OVERRIDES)
if release in {'R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R121_PROTECTED_OVERRIDES)
protected.update(R140_SOURCE_ONLY_PROTECTED_OVERRIDES)
if release == 'R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH':protected.update(R142_PROTECTED_OVERRIDES)
if release in {'R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R143_PROTECTED_OVERRIDES)
if release in {'R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R144_PROTECTED_OVERRIDES)
if release in {'R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R145_PROTECTED_OVERRIDES)
if release in {'R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R149_PROTECTED_OVERRIDES)
if release in {'R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R152_PROTECTED_OVERRIDES)
if release in {'R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R153_PROTECTED_OVERRIDES)
if release in {'R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R154_PROTECTED_OVERRIDES)
if release in {'R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R155_PROTECTED_OVERRIDES)
if release in {'R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R157_PROTECTED_OVERRIDES)
if release in {'R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:protected.update(R158_PROTECTED_OVERRIDES)
if release=='R160_F1_2_PRIVACY_DISCLOSURE':protected.update(R160_PROTECTED_OVERRIDES)
if release in {'E2_GUIDES_R1','N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:protected=E2_PROTECTED_SNAPSHOT.copy()
if release in {'A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 protected['deploy/live/lab-command.js']='b139e284cb66761a48f89444539c8eb646b16d30d0366dc96598dfcbc84508fa'; protected['app/sitemap.ts']='9b5e67c40f9dd4015a3aa5f6d019a9921a0db2d92518e6f90232904189d4446b'; protected['deploy/live/sitemap.xml']='527940b2f4ad863bca878f71ff7ba207719487fdfb539c29f13eccbc29c21c1a'
if release in {'A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 protected['app/sitemap.ts']='27e74312b36e1bd933f605c7e22e964db655b993c31b1f679acbe9657963c386'; protected['deploy/live/sitemap.xml']='bbe77ed93ba201fe76f0dcff569046461ad0115c9caffcd4014f502622dff879'
if release in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}: protected['deploy/live/vercel.json']='82f34e283fdd17aa9aaf8c2f80ea4bec1a359085a922b6e032a007aca93ce50e'
if release=='A9_REAL_PROJECTS_R1': protected['README.md']='25732ce4d3de224ac9e2fb8991bef51b43168387e13e4579b2baec6c1621ae3c'
if release in {'N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}: protected.update({'README.md': '0cfb62e1b6999bfa7c3f7de9bcd5e0d2ecc943961750d8c4e416c9a22e44763d', 'app/sitemap.ts': 'cc84844be134ad20c649c64563e1844156ad7800af906684f884bfaf5263d1e9', 'deploy/live/sitemap.xml': 'e5bcd0325e6437635eae499f047f7bd1d2ed51eb18529b1bc4fa46ea2c3db36c', 'deploy/live/llms.txt': 'f595e63b9df6ff5a341f17b19c6505319d4553b4a71c9cac5b30e745f37f99de'})
if release in {'E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 protected.update({
  'deploy/live/vercel.json':'7ef773d9f03dce3568d6b0a11629049a58b462eb7ac2f333c5ffaee5ac1af450',
  'deploy/live/lab-command.js':'25dc752513a072fafa2b69019a5d6695b79c96b3e6a19e72a8f8722194e1e2aa',
  'app/sitemap.ts':'6bb874d5610e5f08635c7e7dbc8d3085ba9b11bd1df243a325d7d78e1f5b832f',
  'deploy/live/sitemap.xml':'d683b0464c737abcb5779ddb2e09451dd622c460f965273adb7efc5cafdb9633',
 })
# E3.1: pin only the four deliberately changed protected artifacts to exact release bytes.
# All other protected files remain under the inherited immutable D4 hashes.
if release in {'E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 protected.update({
  'app/sitemap.ts':'2ba076f076e01f7ab33f202062df55b538bf941a4e675c8f17928bbd3cbc68e2',
  'deploy/live/sitemap.xml':'eb2b9fb02be00865751474fdcf08651f458f624c0e877ad4d338cd5320abb0c3',
  'deploy/live/vercel.json':'244c604c25328224efcb9316f19a39931ec19f627a508482e0d5e34502bc19da',
  'components/workshop/WorkshopShell.tsx':'42f7db61455c39d6389846e8da3bc9eefd3f735a0d60b831a03d31c7398ccdee',
 })
 expected_e32_sitemap_lastmod = '2026-10-09' if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} else '2026-10-08'
 if release in ('T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'): expected_e32_sitemap_lastmod = '2026-10-11'
 if release=='PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015': expected_e32_sitemap_lastmod = '2026-10-15'
 import site_r31_sitemap_r2_profile as sitemap_r2
 if lt10:
  require(len(lt10_reviewed_dates) == admitted_route_count(), "LT-10 reviewed sitemap coverage")
 elif site_a2_mode:
  site_a2_d4.verify_sitemap(ROOT)
 elif sitemap_r2.active():
  sitemap_r2.check_release()
  require('const lastModified = "2026-10-16";' in read('app/sitemap.ts'),'R2 exact standard sitemap source day')
  require(read('deploy/live/sitemap.xml').count('<lastmod>2026-10-16</lastmod>')==54
          and read('deploy/live/sitemap.xml').count('<lastmod>2026-10-15</lastmod>')==2,
          'R2 54 normal + 2 universe lastmod cardinality')
 else:
  require(f'lastModified = "{expected_e32_sitemap_lastmod}"' in read('app/sitemap.ts'),'E3.1 sitemap source freshness')
  require(read('deploy/live/sitemap.xml').count(f'<lastmod>{expected_e32_sitemap_lastmod}</lastmod>')==(56 if release=='PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015' else 54 if release in ('PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015') else admitted_route_count()),'E3.1 sitemap static freshness route authority')
 require('Практический ИИ · онлайн / Пхукет' in read('components/workshop/WorkshopShell.tsx'),'E3.1 RU footer caption')
 require('Content-Security-Policy' in read('deploy/live/vercel.json'),'E3.1 CSP retained')
# E3.2: release-specific byte seal for nine approved RU glossary/UI source assets.
# All other original D4 protected hashes remain active and unchanged.
if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 protected.update({'deploy/live/lab-command.js': '967f8b85b31a079e3077dd41fe0cf66305d59895cf06211f9baf4aca443d9ea3', 'components/ProgramMatcher.tsx': '8b82ff5b8c44c55b1898aab6009327d4526cfc27b7b922ee16c7658a774bdc3c', 'components/SystemChallenge.tsx': '5550a8e921903d17ce001dd130bbd6d7d64fc426b6b943b0a6fe02656ca7d9f6', 'components/ProofLab.tsx': 'a590a9ff0bf861c1fc137ed93abd45dece4e57b03cd63ac4004d831648e38d1d', 'components/BriefCompiler.tsx': 'df07709cad7bbe97f0502a2fc6e3442bbf18bd0804e05c2130d7ed27284cc48b', 'components/ProjectStudio.tsx': '8b2ac3c0da20220725e632c450d69e113043607c4ad4150f77c4e293d841aba8', 'components/SkillGraph.tsx': 'f1059fc52093d1add99322208a86f1a23336585c36ea99472bba72dfdbe4cf46', 'components/LabCommand.tsx': '4e3c6e8db7ca23e18be7d0f2d1f81184278d46a086916aa907d02f7bcb055b2b', 'components/workshop/WorkshopShell.tsx': 'b2b1dadd2d33f99681bc64c071a0a5bcca91731fe96ca892300f0c2e204e2b57'})
 protected['deploy/live/vercel.json']='455d618b9ebd78b4c3f7d40d837e0c3362d4023e84beede5c252a4b206d8b933'
 protected['app/sitemap.ts']='dbc041229d4a81b88057928ecb9f49dc90add676cc9aee88bbbdda3a4526d3f2'; protected['deploy/live/sitemap.xml']='165e7afc60d7c9d330594f69133b04f00cb91192ffe59794868cb13964cf1e41'
 require('Content-Security-Policy' in read('deploy/live/vercel.json'),'E3.2 CSP retained')
 require('data-lab-command-open' in read('deploy/live/lab-command.js'),'E3.2 command opener')
 require('e.key.toLowerCase()' in read('deploy/live/lab-command.js'),'E3.2 keyboard shortcut')

# E3.4: only the two reviewed RU audience routes and their source/verifier/manifest files.
# All inherited E3.2 and earlier byte seals stay active unchanged.
if release in {'E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 protected.update({'components/workshop/AgentSafetyLesson.tsx': '2f8e73d06debbce37e58fc5abb91f662c55ada9bd12bafdd7a1d991d0edc0105', 'components/workshop/WorkshopAudience.tsx': '6f49c5a4394db2818342e8d9ea1b786f733e0abca54b9b83ccc7d7bf6c03ba67', 'scripts/build_n15_agent_safety.py': 'b272f8206bec06f9802e745283642d83d14730d18c863297d16a45c68425f182', 'scripts/check_e3_4_ai_safety.py': '648d976993fa471946edb980e1e13e3e704559164bf6f7c69c8458eb0dbf9d62', 'data/e3_4_ru_route_sha_pins.json': 'd3dbbc063156f2c6ad1492c191b12f747116ec2f40225a34d13bc4a3ba671e90', 'deploy/live/personal.html': '83be5caa0931c331fb8261c5e3475ca3ccf74a17e686a3d69c9c91c145557bd3', 'deploy/live/teens.html': '93d7cbf210cdee8ba0c62fbe2216d37e9f63c0125edcff9267c69936929c7e58', 'deploy/live/_release.json': 'ed6f9270d56b6d2be2c02fb51fcf8b1f23ec518209dc36d00563ad8397f9cb53'})
# E3.4: compare to the Git blob (LF) SHA for exactly these three files.
# A checkout may use LF (GitHub Linux) or CRLF (Windows); other files still require exact bytes.
E34_GIT_EOL_SOURCE_FILES = frozenset({
    'scripts/build_n15_agent_safety.py',
    'scripts/check_e3_4_ai_safety.py',
    'data/e3_4_ru_route_sha_pins.json',
})
def e34_repo_byte_sha(rel):
    raw = source_path(rel).read_bytes()
    lf = raw.replace(b'\r\n', b'\n')
    require(raw.count(b'\r\n') in {0, raw.count(b'\n')} and b'\r' not in lf, f'E3.4 invalid mixed line endings {rel}')
    return hashlib.sha256(lf).hexdigest()


# E3.5 specific, LF/CRLF-portable exact seals, preserving all previous release pins.
E35_CANONICAL_FILES = frozenset(('app/globals.css', 'components/PromptAuditor.tsx', 'components/workshop/WorkshopPricing.tsx', 'data/e3_5_heading_pins.json', 'deploy/live/_release.json', 'deploy/live/en.html', 'deploy/live/en/pricing.html', 'deploy/live/index.html', 'deploy/live/pricing.html', 'deploy/live/workshop.css', 'scripts/check_e3_5_heading_structure.py'))
if release=='E3_5_HEADING_STRUCTURE_R1':
 protected.update({'app/globals.css': '63d69aa9e9bddbe07c2b5642e4f72c04745c46bc6505a9824041a84707e11688', 'components/PromptAuditor.tsx': '9efd20cf66fa1af7449a9455a02f94953257c2bd3a1386c1a1dca9bd88b4b1f3', 'components/workshop/WorkshopPricing.tsx': 'c0ecc8a1f9e242b87860c438dd0beb01c3221beb53b03fd6fb2a1a1180eb09bd', 'data/e3_5_heading_pins.json': 'c7a65c3e4dfb110bbaa573f2c7f4939ee55753215e1b86f829ab84ce5ad9037d', 'deploy/live/_release.json': '1fa3f65800dc734ed976b06b5c4f6fe96a13ec61fb3a57e2d2f4fab2136c499e', 'deploy/live/en.html': 'd9c3804919254d78fd73a8ebeaa3b6ffd42a6c2b4c7ff1d291ad929f98be2e36', 'deploy/live/en/pricing.html': 'd240c6ac48a372f59f650aef52e5c474b224821b540d7bb65f0a6408116583cf', 'deploy/live/index.html': 'f380d4f0d889829bd507dd32efb03a690fed5d7e51bb27b2c67bfd89de07523a', 'deploy/live/pricing.html': '34c78eedc53ce9e68621f3a1f58f58afee757dcc3e02d60cb809ac4ab550ffb4', 'deploy/live/workshop.css': 'f6cfcfb57dbf3fe22397a49f661f04cff3cd5ef72a879ad8a66c75cdf1cee658', 'scripts/check_e3_5_heading_structure.py': 'd7920ee97047033afa12617ed011147eafc33f87e0d95cc35c8a1548b5b62f43'})
if release=='E3_6_WORKSHOP_HERO_PANEL_R1': protected['deploy/live/_release.json']='3b762726614a3a0cf292abf23501be4f68d49df857f72bed26065e6515103c81'
# T1.6F2G: future-only 54/98 release and exact SEO asset pins; historic SHA seals retained.
if release=='T1_6F2_ADULT_FIRST_TASKS_R1':
 require(manifest.get('schema')=='ai-skill-lab.static-release.v1' and manifest.get('file_count')==98 and len(manifest.get('files',[]))==98,'F2 future release schema / 98 records')
 require(manifest.get('payload_sha256')=='188c0b7c3204dd4c1366a51facafeb09421c929e58913e34c7500d9fdf2ea30e','F2 future payload SHA')
 future_records=manifest.get('files',[])
 require(hashlib.sha256(''.join(f"{rec['path']}\t{rec['size']}\t{rec['sha256']}\n" for rec in sorted(future_records,key=lambda rec:rec['path'])).encode('utf-8')).hexdigest()=='188c0b7c3204dd4c1366a51facafeb09421c929e58913e34c7500d9fdf2ea30e','F2 future 98-asset digest')
 protected.pop('deploy/live/_release.json',None)  # replaced by digest+schema+inventory checks only for F2
 protected['deploy/live/sitemap.xml']='413590018e11b8ae516534fa8f9b1b739077c7343ab5c312acf68017849f134c'
 protected['deploy/live/llms.txt']='d10072a8332312030a015f62f60c5ae4af48b9d5fa7c0089c628f9e02dbc93c5'

if release=='T1_6F2_ADULT_FIRST_TASKS_R1':
 protected.update({'README.md': '36eac170fb5d428e2cca290db993527c8babe51fd428cf605ac1e791aeeba822', 'app/sitemap.ts': '1137cb927e61acd85b255935d591b93379d01e6c10ed5309656a874d2a791a54', 'deploy/live/sitemap.xml': '921f6e6a03e23cbf79d7a6efd8006bcea1f879e923fd03575839b751fd5a0d76', 'deploy/live/vercel.json': 'ba4fefee6a7401d7959473bc126ce743eaccacddda2fdffacb9a725afc8f049e'})
if release in ('PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'):
 from phuket_release_profile import inherited_pin_overrides
 overrides = inherited_pin_overrides()
 protected.update({k: v for k, v in overrides.items() if k in protected})
if release in {"PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015", "PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015"}:
 from phuket_universe_r7_release_profile import profile as r7_profile
 protected["components/workshop/WorkshopShell.tsx"]=r7_profile()["r7_source_sha256"]["components/workshop/WorkshopShell.tsx"]
if lt10:
 # Use the immutable reviewed Git parent for protected source and static
 # paths. Its only protected static exceptions are sealed by verify_lt10.
 for rel in protected:
  if rel == "deploy/live/_release.json":
   protected[rel] = LT10_MANIFEST_SHA256
  elif rel == "deploy/live/vercel.json":
   protected[rel] = next(row["sha256"] for row in manifest["files"] if row["path"] == "vercel.json")
  else:
   parent = subprocess.check_output(["git", "show", f"{LT10_METADATA_PARENT}:{rel}"], cwd=ROOT)
   protected[rel] = hashlib.sha256(parent).hexdigest()
elif site_a2_mode:
 protected.update(site_a2_d4.admit(ROOT))
for rel,digest in protected.items():
 require((site_a2_d4.source_sha(ROOT,rel) if site_a2_mode and rel in site_a2_d4.PINNED else e34_repo_byte_sha(rel) if (release in {'E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} and rel in E34_GIT_EOL_SOURCE_FILES) or (release=='E3_5_HEADING_STRUCTURE_R1' and rel in E35_CANONICAL_FILES) else sha(rel))==digest,f'protected byte drift {rel}')
for locale in ('ru','en'):
 en=locale=='en'; prefix='en/' if en else ''
 for route in ROUTES:
  rel=f'app/{prefix}{route}/page.tsx'; t=read(rel); wrapper='WorkshopEditorial' if route in {'parents','phuket','studio','build'} else 'WorkshopInteractive'
  require(f'<{wrapper} locale="{locale}" alternateHref="' in t,f'{rel}: Workshop wrapper')
  require('Header' not in t and 'Footer' not in t,f'{rel}: legacy shell import/mount')
  require('<main id="main"' in t,f'{rel}: main preserved')
for rel in TARGET:
 t=read('deploy/live/'+rel); en=rel.startswith('en/'); route=rel.split('/')[-1][:-5]; alt='/'+route if en else '/en/'+route; start='/en/start' if en else '/start'
 require('<header class="workshopHeader">' in t and '<header class="nav">' not in t,f'{rel}: static Workshop shell')
 require('<link rel="stylesheet" href="/workshop.css">' in t and 'href="/style.css"' not in t,f'{rel}: static Workshop stylesheet')
 require(t.count('data-lab-command-open')==1 and t.count('src="/lab-command.js"')==1,f'{rel}: LAB runtime')
 require(f'href="{alt}"' in t and f'href="{start}' in t,f'{rel}: alternate/start')
 require(t.count('<h1')==1,f'{rel}: one h1')
 require('fonts.googleapis.com' not in t and 'fonts.gstatic.com' not in t and '[response time]' not in t and '[срок ответа]' not in t,f'{rel}: forbidden design residue')
semantic={
'parents.html':['FOR PARENTS · 8–18','Сам формулирует цель','ChatGPT и возраст','Family Concierge','https://help.openai.com/en/articles/8313401','/safety'],
'en/parents.html':['FOR PARENTS · 8–18','Defines the goal','ChatGPT and age','Family Concierge','https://help.openai.com/en/articles/8313401','/en/safety'],
'phuket.html':['PHUKET · ONLINE WORLDWIDE','по предварительной договорённости','Работа из любой страны'],
'en/phuket.html':['PHUKET · ONLINE WORLDWIDE','prior arrangement','regardless of country'],
'studio.html':['AI STUDIO / BUILD WITH US','CUSTOM SCOPE','Ship / Revise / Stop','гарантированного ROI'],
'en/studio.html':['AI STUDIO / BUILD WITH US','CUSTOM SCOPE','Ship / Revise / Stop','guaranteed ROI'],
'build.html':['BUILD STORY / OPEN PROVENANCE','/_release.json','Failure log','BLOCKED'],
'en/build.html':['BUILD STORY / OPEN PROVENANCE','/_release.json','Failure log','BLOCKED']}
for rel,tokens in semantic.items():
 text=read('deploy/live/'+rel)
 for token in tokens:
  expected = 'ПХУКЕТ · ОНЛАЙН' if release in {'E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} and rel == 'phuket.html' and token == 'PHUKET · ONLINE WORLDWIDE' else token
  if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
   local={
    ('parents.html','FOR PARENTS · 8–18'):'РОДИТЕЛЯМ · 8–18',
    ('studio.html','AI STUDIO / BUILD WITH US'):'СТУДИЯ / СОБИРАЕМ ВМЕСТЕ',
    ('studio.html','Ship / Revise / Stop'):'выпустить, доработать или остановить',
    ('build.html','BUILD STORY / OPEN PROVENANCE'):'КАК СДЕЛАН САЙТ / ОТКРЫТАЯ ИСТОРИЯ',
    ('build.html','Failure log'):'Журнал сбоев',
    ('build.html','BLOCKED'):'ЗАБЛОКИРОВАН',
   }
   expected=local.get((rel,token),expected)
  if site_a2_mode or lt10: expected=site_a2_d4.semantic(rel,token,expected)
  require(expected.lower() in text.lower(),f'{rel}: semantic {expected}')
interactive={
'curriculum.html':['data-skill-graph','data-skill-key="adult"','INDEPENDENT','GOVERNED'],'en/curriculum.html':['data-skill-graph','data-skill-key="adult"','INDEPENDENT','GOVERNED'],
'matcher.html':['data-kind="audience"','data-kind="goal"','data-kind="depth"','matcher-output'],'en/matcher.html':['data-kind="audience"','data-kind="goal"','data-kind="depth"','matcher-output'],
'challenge.html':['data-system-challenge','data-challenge-key','DEFINE','SHIP'],'en/challenge.html':['data-system-challenge','data-challenge-key','DEFINE','SHIP'],
'proof.html':['data-proof-key','data-brief-compiler','id="brief-compiler"','HUMAN GATE:'],'en/proof.html':['data-proof-key','data-brief-compiler','id="brief-compiler"','HUMAN GATE:'],
'projects.html':['data-project-studio','data-project-filter','data-project-tags','/project-filter.js'],'en/projects.html':['data-project-studio','data-project-filter','data-project-tags','/project-filter.js']}
for rel,tokens in interactive.items():
 text=read('deploy/live/'+rel)
 for token in tokens:
  expected='САМОСТОЯТЕЛЬНО' if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} and rel=='curriculum.html' and token=='INDEPENDENT' else ('КОНТРОЛИРУЕМО' if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} and rel=='curriculum.html' and token=='GOVERNED' else token)
  if site_a2_mode or lt10: expected=site_a2_d4.semantic(rel,token,expected)
  require(expected in text,f'{rel}: interactive {expected}')
if release in {'R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'}:
 brand_path='M12 1 23 23H1Zm-1 9h2L16 14H8Zm-1.5 6h5L19 23H5Z'
 source_shell=read('components/workshop/WorkshopShell.tsx')
 source_mark=f'<span className={{styles.mark}} aria-hidden="true"><svg viewBox="0 0 24 24"><path fillRule="evenodd" d="{brand_path}" /></svg></span><span>AI SKILL LAB</span>'
 require(source_shell.count(source_mark)==1,'R111B source mark exact once')
 require('aria-hidden="true">A</span><span>AI SKILL LAB' not in source_shell,'R111B source legacy A absent')
 source_css='.mark{display:flex;width:30px;height:30px;color:var(--acid);flex:none}.mark svg{display:block;width:100%;height:100%;fill:currentColor}'
 require(source_css in read('components/workshop/WorkshopShell.module.css'),'R111B source mark CSS')
 static_mark=f'<span class="workshopMark" aria-hidden="true"><svg viewBox="0 0 24 24"><path fill-rule="evenodd" d="{brand_path}"/></svg></span><span>AI SKILL LAB</span>'
 brand_html=list(LIVE.rglob('*.html'))
 require(len(brand_html)==51,'R111B brand 51 HTML')
 for hp in brand_html:
  ht=hp.read_text(encoding='utf-8'); require(ht.count(static_mark)==1,f'R111B static mark {hp.relative_to(LIVE)}'); require('aria-hidden="true">A</span><span>AI SKILL LAB' not in ht,f'R111B legacy A {hp.relative_to(LIVE)}')
 static_css='.workshopMark{display:inline-flex;width:26px;height:26px;margin-right:10px;flex:none;color:var(--acid)}.workshopMark svg{display:block;width:100%;height:100%;fill:currentColor}'
 require(static_css in read('deploy/live/workshop.css'),'R111B static mark CSS')
 fav='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style>path{fill:#b9ff3f}@media(prefers-color-scheme:light){path{fill:#0b0d10}}</style><path fill-rule="evenodd" d="'+brand_path+'"/></svg>'+chr(10)
 require(not (ROOT/'app/icon.svg').exists(),'R126 file-based source favicon absent')
 require(read('public/favicon.svg')==fav,'R126 source favicon exact')
 require(read('deploy/live/favicon.svg')==fav,'R111B static favicon exact')
require_public_html(LIVE)
all_html=list(LIVE.rglob('*.html'));public=[p for p in all_html if p.name!='404.html']
require(len(all_html)==admitted_route_count()+1,'approved static HTML files')
workshop=sum('<header class="workshopHeader">' in p.read_text(encoding='utf-8') for p in public);legacy=sum('<header class="nav">' in p.read_text(encoding='utf-8') for p in public)
require(manifest.get('schema')=='ai-skill-lab.static-release.v1','release schema');states={'R99_D4':(36,10),'R100_D5':(46,0),'R101B_D6_PUBLIC_FORM':(46,0),'R102_D7_CUSTOM_DOMAIN_CANONICAL':(46,0),'R103_D8_LEGACY_PUBLIC_HOST_REDIRECT':(46,0),'R109A_CRITICAL_VISUAL_FIX':(46,0),'R109A_REVIEW_REPAIR':(46,0),'R109D_404_LEGACY_HOST':(46,0),'R109B_TRUTH_FORM_ALIGNMENT':(46,0),'R109E_GLYPH_SPACING_VISUAL':(46,0),'R109F_STRUCTURED_DATA':(46,0),'R110A_OPERATOR_LEAD_INBOX':(46,0),'R110B_LEAD_TELEGRAM_NOTIFICATION':(46,0),'R110C_BRAND_LOGO':(46,0),'R111A_NOSCRIPT_FORM_FALLBACK':(46,0),'R111B_BRAND_MARK_FAVICON':(46,0),'R111C_RU_TITLE_LOCALIZATION':(46,0),'R111D_SITEMAP_LASTMOD':(46,0),'R112_PLATFORM_SHORTCUT_TITLES':(46,0),'R114_BRAND_TOUCH_TARGET':(46,0),'R115_WORKSHOP_TYPOGRAPHY':(46,0),'R116_MONETARY_TYPOGRAPHY':(46,0),'R117_GLYPH_FALLBACK':(46,0),'R121_SITEMAP_LASTMOD_REFRESH':(46,0),'R130_STATIC_H2_OVERFLOW_GUARD':(46,0),'R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH':(46,0),'R143_R136_A1_A8_CLOSEOUT':(46,0),'R144_ICON_CACHE_PARITY':(46,0),'R145_PWA_INSTALLABILITY':(46,0),'R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND':(46,0),'R149_D1_0_WORKSHOP_SHELL':(46,0),'R149_D1_0_VIEWPORT_CLOSEOUT':(46,0),'R151_E1_1_WEB_ANALYTICS':(46,0),'R152_E1_2_CACHE_POLICY':(46,0),'R153_E1_4_INTRO_CALL':(46,0),'R154_E1_5_METADATA':(46,0),'R155_E1_6_MOBILE_HEADER':(46,0),'R156_I1_2_INDEXNOW':(46,0),'R157_I1_3_INDEXABILITY':(46,0),'R158_F1_2_MATCHER_V2':(46,0),'R160_F1_2_PRIVACY_DISCLOSURE':(46,0),'E2_GUIDES_R1':(50,0),'N15_AGENT_SAFETY_R1':(50,0),'A4_PHUKET_LOCAL_R1':(50,0),'A3_CALCOM_R1':(50,0),'A5_MENTOR_R1':(50,0),'E1_3_POST_SUBMIT_R1':(50,0),'DESIGN_TYPOGRAPHY_R1':(50,0),'OG20_R1':(50,0),'A7_SAFETY_QUIZ_R1':(50,0),'A8_PROMPT_AUDITOR_R1':(50,0),'A9_REAL_PROJECTS_R1':(50,0),'N25_CERTIFICATE_RECORD_R1':(52,0),'E3_8_LEAD_EVENTS_R1':(52,0),'E3_1_RU_SEO_R1':(52,0),'E3_3_H1_ACTION_R1':(52,0),'E3_2_RU_GLOSSARY_R1':(52,0),'E3_4_AI_SAFETY_AUDIENCE_R1':(52,0),'E3_5_HEADING_STRUCTURE_R1':(52,0),'E3_6_WORKSHOP_HERO_PANEL_R1':(52,0),'T1_6F2_ADULT_FIRST_TASKS_R1':(54,0), 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014': (54,0), 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014': (54,0), 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015': (54,0), 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015': (54,0), 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014':(54,0)};require(release in states,f'unsupported release state {release!r}')
if release in states:
 from guide_route_admission import restored_guide_routes
 expected_workshop,expected_legacy=states[release]
 expected_workshop += len(NEW_ROUTES if lt10 else restored_guide_routes())
 require(workshop==expected_workshop,f'Workshop pages {workshop} != {expected_workshop} for {release}');require(legacy==expected_legacy,f'legacy pages {legacy} != {expected_legacy} for {release}')
expected_files=116 if lt10 else u1.profile()["file_count"] if u1.active() else 98 if release=='T1_6F2_ADULT_FIRST_TASKS_R1' else 96 if release in {'N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} else 94 if release in {'A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1'} else 93 if release=='A7_SAFETY_QUIZ_R1' else 92 if release=='OG20_R1' else 72 if release in {'A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1'} else 71 if release in {'E2_GUIDES_R1','N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1'} else 67 if release in {'R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 66 if release in {'R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 65 if release in {'R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 63 if release in {'R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY'} else 61 if release in {'R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 59 if release in {'R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE'} else 58;require(manifest.get('file_count')==expected_files,f'{expected_files} release files')
actual={p.relative_to(LIVE).as_posix():(len(p.read_bytes()),hashlib.sha256(p.read_bytes()).hexdigest()) for p in LIVE.rglob('*') if p.is_file() and p.name!='_release.json'}
listed={x['path']:(x['size'],x['sha256']) for x in manifest.get('files',[])};require(actual==listed,'manifest exact file bytes');payload=sum(x[0] for x in actual.values());payload_limit=u1.profile()["budgets"]["payload_max_bytes"] if u1.active() else 1200*1024 if release == 'T1_6F2_ADULT_FIRST_TASKS_R1' else 1140*1024 if release in {'E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} else 1120*1024 if release in {'N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'} else 1096*1024 if release=='A9_REAL_PROJECTS_R1' else 1086*1024 if release=='A8_PROMPT_AUDITOR_R1' else 1080*1024 if release in {'OG20_R1','A7_SAFETY_QUIZ_R1'} else 900*1024 if release in {'N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1'} else 850*1024 if release=='E2_GUIDES_R1' else 782*1024 if release=='R160_F1_2_PRIVACY_DISCLOSURE' else 779*1024 if release=='R158_F1_2_MATCHER_V2' else 775*1024 if release=='R157_I1_3_INDEXABILITY' else 763*1024 if release in {'R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW'} else 749*1024 if release=='R154_E1_5_METADATA' else 701*1024 if release=='R153_E1_4_INTRO_CALL' else 679*1024 if release in {'R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY'} else 676*1024 if release in {'R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT'} else 636*1024 if release in {'R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND'} else 618*1024 if release=='R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH' else 608*1024 if release in {'R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD'} else 528384
if lt10: payload_limit=lt10_limit
elif site_a2_mode: payload_limit=site_a2_d4.exact_payload_limit(payload)
require(payload<=payload_limit,f'payload {payload} > {payload_limit}')
require(len({('/' if p.name=='index.html' else '/en' if p.relative_to(LIVE).as_posix()=='en.html' else '/'+p.relative_to(LIVE).as_posix()[:-5]) for p in public})==admitted_route_count(),'approved public routes')
css=read('deploy/live/workshop.css');guard='.labDialog :is(p,.proofConsoleTop,.proofConsoleFoot){display:flex;gap:8px;flex-wrap:wrap}.labDialog :is(a,button){padding:13px}'
require(css.count(guard)==1,'C1 Lab spacing guard exactly once');require('@import' not in css and 'fonts.googleapis.com' not in css and 'fonts.gstatic.com' not in css,'Workshop CSS self-contained')
r109e_guards=['.workshopFooter>div{display:flex;flex-direction:column}','.workshopFooter nav{display:flex;flex-wrap:wrap;gap:16px}','.workshopFooter{border-bottom:0;border-top:1px solid var(--b)}','.bandSteps{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--b)}','.heroActions,.sectionActions{display:flex;flex-wrap:wrap;gap:10px}','.proofFlow article>span,.proofFlow article>b{display:block}','.projectStudioStatus>strong,.projectStudioStatus>span{display:block}']
if release in {'R109E_GLYPH_SPACING_VISUAL','R109F_STRUCTURED_DATA','R110A_OPERATOR_LEAD_INBOX','R110B_LEAD_TELEGRAM_NOTIFICATION','R110C_BRAND_LOGO','R111A_NOSCRIPT_FORM_FALLBACK','R111B_BRAND_MARK_FAVICON','R111C_RU_TITLE_LOCALIZATION','R111D_SITEMAP_LASTMOD','R112_PLATFORM_SHORTCUT_TITLES','R114_BRAND_TOUCH_TARGET','R115_WORKSHOP_TYPOGRAPHY','R116_MONETARY_TYPOGRAPHY','R117_GLYPH_FALLBACK','R121_SITEMAP_LASTMOD_REFRESH','R130_STATIC_H2_OVERFLOW_GUARD','R142_A9_A11_FOOTER_TOOLCHAIN_PROOF_TRUTH','R143_R136_A1_A8_CLOSEOUT','R144_ICON_CACHE_PARITY','R145_PWA_INSTALLABILITY','R147_C2_DEPLOYMENT_FILTER_PWA_BACKGROUND','R149_D1_0_WORKSHOP_SHELL','R149_D1_0_VIEWPORT_CLOSEOUT','R151_E1_1_WEB_ANALYTICS','R152_E1_2_CACHE_POLICY','R153_E1_4_INTRO_CALL','R154_E1_5_METADATA','R155_E1_6_MOBILE_HEADER','R156_I1_2_INDEXNOW','R157_I1_3_INDEXABILITY','R158_F1_2_MATCHER_V2','R160_F1_2_PRIVACY_DISCLOSURE','E2_GUIDES_R1','N15_AGENT_SAFETY_R1','A4_PHUKET_LOCAL_R1','A3_CALCOM_R1','A5_MENTOR_R1','E1_3_POST_SUBMIT_R1','DESIGN_TYPOGRAPHY_R1','OG20_R1','A7_SAFETY_QUIZ_R1','A8_PROMPT_AUDITOR_R1','A9_REAL_PROJECTS_R1','N25_CERTIFICATE_RECORD_R1','E3_8_LEAD_EVENTS_R1','E3_1_RU_SEO_R1','E3_3_H1_ACTION_R1','E3_2_RU_GLOSSARY_R1','E3_4_AI_SAFETY_AUDIENCE_R1','E3_5_HEADING_STRUCTURE_R1','E3_6_WORKSHOP_HERO_PANEL_R1','T1_6F2_ADULT_FIRST_TASKS_R1', 'PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'}:
 for visual_guard in r109e_guards:require(visual_guard in css,f'R109E visual guard {visual_guard}')
workflow=read('.github/workflows/static-qa.yml');preflight=read('scripts/preflight_release.py');require(workflow.count('python scripts/check_workshop_d4.py')==1,'workflow D4 exactly once');require(preflight.count('scripts/check_workshop_d4.py')==1,'preflight D4 exactly once')
print(f'workshop_d4_checks={checks} target_pages=18 workshop_pages={workshop} legacy_pages={legacy} routes={admitted_route_count()} html={len(all_html)} files={expected_files} payload_bytes={payload} headroom={payload_limit-payload}')
if errors:
 print('WORKSHOP_D4_FAIL');[print('FAIL:',e) for e in errors];sys.exit(1)
print('WORKSHOP_D4_PASS')

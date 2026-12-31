#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "deploy/live/_release.json"

CHECKS = [
    ("eslint", ["python", "scripts/check_eslint_gate.py"]),
    ("phuket_release_r3", ["python", "scripts/check_phuket_release_r3.py"]),
    ("static_release", ["python", "scripts/check_static_release.py"]),
    ("d1_text_parity", ["python", "check_text_parity.py", "compare", "--dir", "deploy/live", "--baseline", "baseline_live_20260926.json", "--allow", "allow_d1.json"]),
    ("d1_shell", ["python", "scripts/check_d1_shell.py"]),
    ("design_typography_r1", ["python", "scripts/check_design_typography_r1.py"]),
    ("og20_r1", ["python", "scripts/check_og20_r1.py"]),
    ("a7_safety_quiz", ["python", "scripts/check_a7_safety_quiz.py"]),
    ("a7_safety_quiz_runtime", ["node", "scripts/check_safety_quiz_runtime.mjs"]),
    ("a8_prompt_auditor", ["python", "scripts/check_a8_prompt_auditor.py"]),
    ("a8_prompt_auditor_runtime", ["node", "scripts/check_prompt_auditor_runtime.mjs"]),
    ("search_metadata", ["python", "scripts/check_search_metadata.py"]),
    ("llms_txt", ["python", "scripts/check_llms_txt.py"]),
    ("structured_data", ["python", "scripts/check_structured_data.py"]),
    ("security_headers", ["python", "scripts/check_security_headers.py"]),
    ("static_performance", ["python", "scripts/check_static_performance.py"]),
    ("transfer_performance", ["node", "scripts/check_transfer_performance.mjs"]),
    ("typography_runtime", ["node", "--experimental-websocket", "scripts/check_typography_runtime.mjs"]),
    ("contrast_tokens", ["python", "scripts/check_contrast_tokens.py"]),
    ("motion_policy", ["python", "scripts/check_motion_policy.py"]),
    ("static_accessibility", ["python", "scripts/check_static_accessibility.py"]),
    ("attention_hierarchy", ["python", "scripts/check_attention_hierarchy.py"]),
    ("workshop_d1", ["python", "scripts/check_workshop_d1.py"]),
    ("workshop_d2", ["python", "scripts/check_workshop_d2.py"]),
    ("workshop_d3", ["python", "scripts/check_workshop_d3.py"]),
    ("workshop_d4", ["python", "scripts/check_workshop_d4.py"]),
    ("seo_method_d5_successor", ["python", "-B", "scripts/test_seo_method_d5_successor_r1.py"]),
    ("seo_method_static_successor", ["python", "-B", "scripts/test_seo_method_static_release_profile_r1.py"]),
    ("workshop_d5", ["python", "scripts/check_workshop_d5.py"]),
    ("workshop_d6", ["python", "scripts/check_workshop_d6.py"]),
    ("tracked_python_artifacts", ["python", "scripts/check_tracked_python_artifacts.py"]),
    ("python_text_encoding", ["python", "scripts/check_python_text_encoding.py"]),
    ("guide_donor_release", ["python", "-B", "scripts/test_guide_donor_release.py"]),
    ("restored_guides_release", ["python", "-B", "scripts/test_restored_guides_release.py"]),
    ("r711_ahrefs_safety_release", ["python", "-B", "scripts/test_r711_ahrefs_safety_release.py"]),
    ("mobile_lang_focus_a11y_release", ["python", "-B", "scripts/test_mobile_lang_focus_a11y_release.py"]),
    ("turnstile_antispam_release", ["python", "-B", "scripts/test_turnstile_antispam_release.py"]),
    ("turnstile_antispam_runtime", ["node", "scripts/test_turnstile_antispam_runtime.mjs"]),
    ("turnstile_ingress_all", ["node", "--test", "services/lead-ingress/test/lead.test.mjs",
                             "services/lead-ingress/test/route.test.mjs",
                             "services/lead-ingress/test/event.test.mjs",
                             "services/lead-ingress/test/telegram-faq.test.mjs",
                             "services/lead-ingress/test/turnstile.test.mjs"]),
    ("diagnostic_intent_browser", ["python", "-B", "scripts/test_diagnostic_intent_browser.py"]),
    ("adult_analytics_release", ["python", "-B", "scripts/test_adult_analytics_release.py"]),
    ("adult_analytics_runtime", ["node", "--test", "scripts/test_adult_analytics_runtime.mjs"]),
    ("client_privacy", ["python", "scripts/check_client_privacy.py"]),
    ("e3_8_lead_events", ["python", "scripts/check_e3_8_lead_events.py"]),
    ("e3_1_ru_seo", ["python", "scripts/check_e3_1_ru_seo.py"]),
    ("e3_3_h1_action", ["python", "scripts/check_e3_3_h1.py"]),
    ("e3_2_ru_glossary", ["python", "scripts/check_e3_2_ru_glossary.py"]),
    ("e3_4_ai_safety", ["python", "scripts/check_e3_4_ai_safety.py"]),
    ("e3_5_heading_structure", ["python", "scripts/check_e3_5_heading_structure.py"]),
    ("e3_6_hero_panel", ["python", "scripts/check_e3_6_hero_panel.py"]),
    ("t16f2_release_seal", ["python", "scripts/check_t16f2_release_seal.py"]),
    ("e3_8_event_runtime", ["node", "scripts/check_e3_8_event_runtime.mjs"]),
    ("e3_8_event_schema", ["python", "scripts/check_e3_8_event_schema.py"]),
    ("e3_8_event_ingress", ["node", "--test", "services/lead-ingress/test/event.test.mjs"]),
    ("e3_8_event_receiver", ["node", "--test", "services/lead-receiver-cloudflare/test/public-event.test.mjs"]),
    ("public_monitor_test", ["python", "scripts/test_public_monitor.py"]),
    ("public_monitor_contract", ["python", "scripts/check_public_monitor_contract.py"]),
    ("public_monitor_relay", ["node", "--test", "services/lead-receiver-cloudflare/test/public-monitor-relay.test.mjs"]),
    ("lead_ingress", ["node", "--test", "services/lead-ingress/test/lead.test.mjs"]),
    ("telegram_faq_bot", ["node", "--test", "services/lead-ingress/test/telegram-faq.test.mjs"]),
    ("telegram_faq_contract", ["python", "scripts/check_telegram_faq_bot.py"]),
    ("route_service", ["python", "scripts/check_route_service.py"]),
    ("route_rate_receiver", ["node", "--test", "services/lead-receiver-cloudflare/test/route-rate.test.mjs"]),
    ("route_rate_schema", ["python", "scripts/check_route_rate_schema.py"]),
    ("route_privacy", ["python", "scripts/check_route_privacy.py"]),
    ("lead_receiver", ["node", "--test", "services/lead-receiver-cloudflare/test/receiver.test.mjs"]),
    ("telegram_reuse", ["node", "--test", "services/lead-receiver-cloudflare/test/telegram-reuse.test.mjs"]),
    ("lead_schema", ["python", "scripts/check_lead_schema.py"]),
    ("intake_operations", ["python", "scripts/check_intake_operations.py"]),
    ("lead_inbox", ["python", "scripts/check_lead_inbox.py"]),
    ("inline_scripts", ["python", "scripts/check_inline_scripts.py"]),
    ("phuket_universe_u1", ["python", "scripts/check_phuket_universe_u1.py", "--source-only"]),
    ("qa_gate_inventory", ["python", "scripts/check_qa_gate_inventory.py"]),
    ("matcher_runtime", ["node", "scripts/check_matcher_runtime.mjs"]),
    ("start_runtime", ["node", "scripts/check_start_runtime.mjs"]),
    ("public_form_runtime", ["node", "scripts/check_public_form_runtime.mjs"]),
    ("e1_3_post_submit", ["python", "scripts/check_e1_3_post_submit.py"]),
    ("commercial_parity", ["python", "scripts/check_commercial_parity.py"]),
    ("e1_4_intro_flow", ["python", "scripts/check_e1_4_intro_flow.py"]),
    ("e1_5_metadata", ["python", "scripts/check_e1_5_metadata.py"]),
    ("e1_6_mobile_header", ["python", "scripts/check_e1_6_mobile_header.py"]),
    ("e2_guides", ["python", "scripts/check_guides.py"]),
    ("t1_4_translation", ["python", "guides/aiskillab/check_translation_parity.py"]),
    ("n15_agent_safety", ["python", "scripts/check_n15_agent_safety.py"]),
    ("a4_phuket_local", ["python", "scripts/check_a4_phuket_local.py"]),
    ("a3_calcom", ["python", "scripts/check_a3_calcom.py"]),
    ("a5_mentor", ["python", "scripts/check_a5_mentor.py"]),
    ("indexnow", ["python", "scripts/check_indexnow.py"]),
    ("contact_funnel", ["python", "scripts/check_contact_funnel.py"]),
    ("cta_semantics", ["python", "scripts/check_cta_semantics.py"]),
    ("studio_offer", ["python", "scripts/check_studio_offer.py"]),
    ("build_story", ["python", "scripts/check_build_story.py"]),
    ("preflight_safety", ["python", "scripts/check_preflight_safety.py"]),
    ("live_verifier_safety", ["python", "scripts/check_live_verifier_safety.py"]),
    ("legacy_qa_quarantine", ["python", "scripts/check_legacy_qa_quarantine.py"]),
    ("launch_quarantine", ["python", "scripts/check_launch_quarantine.py"]),
    ("faq_parity", ["python", "scripts/check_faq_parity.py"]),
    ("parent_route_parity", ["python", "scripts/check_parent_route_parity.py"]),
    ("brief_compiler", ["python", "scripts/check_brief_compiler.py"]),
    ("brief_compiler_runtime", ["node", "scripts/check_brief_compiler_runtime.mjs"]),
    ("business_decision_gate", ["python", "scripts/check_business_decision_gate.py"]),
    ("trust_route_parity", ["python", "scripts/check_trust_route_parity.py"]),
    ("proof_route", ["python", "scripts/check_proof_route.py"]),
    ("youth_route_parity", ["python", "scripts/check_youth_route_parity.py"]),
    ("youth_policy_freshness", ["python", "scripts/check_youth_policy_freshness.py"]),
    ("navigation_parity", ["python", "scripts/check_navigation_parity.py"]),
    ("lab_command", ["python", "scripts/check_lab_command.py"]),
    ("lab_discoverability", ["python", "scripts/check_lab_discoverability.py"]),
    ("project_studio", ["python", "scripts/check_project_studio.py"]),
    ("project_studio_runtime", ["node", "scripts/check_project_studio_runtime.mjs"]),
    ("a9_real_projects", ["python", "scripts/check_a9_real_projects.py"]),
    ("n25_certificate", ["python", "scripts/check_n25_certificate.py"]),
    ("pilot_simulator", ["python", "scripts/check_pilot_simulator.py"]),
    ("pilot_simulator_runtime", ["node", "scripts/check_pilot_simulator_runtime.mjs"]),
    ("business_calculator", ["node", "scripts/check_r70_business_calculator.mjs"]),
    ("business_calculator_runtime", ["node", "scripts/check_business_calculator_runtime.mjs"]),
    ("curriculum_package_mapping", ["python", "scripts/check_curriculum_package_mapping.py"]),
    ("session_scope", ["python", "scripts/check_session_scope.py"]),
    ("proof_runtime", ["node", "scripts/check_proof_runtime.mjs"]),
    ("skill_graph", ["python", "scripts/check_skill_graph.py"]),
    ("skill_graph_runtime", ["node", "scripts/check_skill_graph_runtime.mjs"]),
    ("system_challenge", ["python", "scripts/check_system_challenge.py"]),
    ("system_challenge_runtime", ["node", "scripts/check_system_challenge_runtime.mjs"]),
    ("lab_hub", ["python", "scripts/check_lab_hub.py"]),
    ("lab_command_runtime", ["node", "scripts/check_lab_command_runtime.mjs"]),
]


def run(name: str, cmd: list[str]) -> dict[str, object]:
    result = subprocess.run(cmd, cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True, env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})
    output = (result.stdout + result.stderr).strip()
    status = "PASS" if result.returncode == 0 else "FAIL"
    print(f"[{name}] {status}")
    if output:
        print(output)
    return {
        "name": name,
        "status": status,
        "returncode": result.returncode,
        "output": output[-8000:],
    }


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def require_release_identity(requested: str) -> str:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    release = manifest.get("release_id")
    if not isinstance(release, str) or not release:
        raise ValueError("release manifest must contain a non-empty release_id")
    if requested != release:
        raise ValueError(f"--release {requested!r} does not match manifest release_id {release!r}")
    return release


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the repository's read-only release QA without building or deploying."
    )
    parser.add_argument("--release", required=True, help="Release ID; must exactly match deploy/live/_release.json release_id.")
    args = parser.parse_args()
    try:
        release = require_release_identity(args.release)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"RELEASE_PREFLIGHT_IDENTITY_FAIL {exc}")
        return 2

    gates = []
    for name, cmd in CHECKS:
        gate = run(name, cmd)
        gates.append(gate)
        if gate["status"] == "FAIL":
            break

    if all(gate["status"] == "PASS" for gate in gates):
        gates.append(run("git_diff_check", ["git", "diff", "--check"]))

    status = "PASS" if all(gate["status"] == "PASS" for gate in gates) else "FAIL"
    receipt = {
        "schema": "ai-skill-lab.preflight.v2",
        "release": release,
        "status": status,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "git": {
            "head": git("rev-parse", "HEAD"),
            "tree": git("rev-parse", "HEAD^{tree}"),
            "branch": git("branch", "--show-current"),
        },
        "gates": gates,
    }
    print("PREFLIGHT_RECEIPT=" + json.dumps(receipt, ensure_ascii=False, separators=(",", ":")))
    print(f"RELEASE_PREFLIGHT_{status} release={release} gates={len(gates)}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

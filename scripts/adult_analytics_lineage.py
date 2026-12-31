"""Select a versioned analytics release for inherited QA gates."""
import adult_analytics_release as r3
import certificate_donor_release as certificate_donors
import diagnostic_intent_release as diagnostic
import guide_donor_release as guide_donors
import sitemap_route_dates_release as sitemap_dates
import telegram_card_release as telegram_card
import universe_en_home_release as universe_home
import restored_guides_release as restored_guides
import r711_ahrefs_safety_release as r711_ahrefs_safety
import mobile_lang_focus_a11y_release as mobile_lang_focus_a11y
import turnstile_antispam_release as turnstile_antispam
import turnstile_r2_release as turnstile_r2

# The selected verifier still has to authenticate its own manifest and payload.
turnstile_current = turnstile_r2 if turnstile_r2.active() else turnstile_antispam


def has_mobile_lang_focus_a11y():
    return mobile_lang_focus_a11y.active() or turnstile_current.active()


def has_r711_ahrefs_safety():
    return r711_ahrefs_safety.active() or has_mobile_lang_focus_a11y()


def has_universe_home():
    return universe_home.active() or restored_guides.active() or has_r711_ahrefs_safety()


def has_telegram_card():
    return telegram_card.active() or has_universe_home()


def has_certificate_links():
    return certificate_donors.active() or has_telegram_card()


def has_route_dates():
    return sitemap_dates.active() or has_certificate_links()


def has_diagnostic_forms():
    return diagnostic.active() or has_route_dates()


def has_guide_links():
    return guide_donors.active() or has_diagnostic_forms()


def current_release():
    """Callers must still admit the selected release using active() and verify()."""
    if turnstile_current.active():
        return turnstile_current
    if mobile_lang_focus_a11y.active():
        return mobile_lang_focus_a11y
    if r711_ahrefs_safety.active():
        return r711_ahrefs_safety
    if restored_guides.active():
        return restored_guides
    if universe_home.active():
        return universe_home
    if telegram_card.active():
        return telegram_card
    if certificate_donors.active():
        return certificate_donors
    if sitemap_dates.active():
        return sitemap_dates
    if diagnostic.active():
        return diagnostic
    return guide_donors if guide_donors.active() else r3

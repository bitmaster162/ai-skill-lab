/* Static export adapter. Keep its readiness and consent behavior in sync with LeadForm.tsx. */
(function () {
  "use strict";
  const form = document.querySelector("form#application-form");
  if (!form || form.dataset.leadBound === "true") return;
  const submit = form.querySelector('button[type="submit"]');
  const readiness = form.querySelector("[data-lead-readiness]");
  const direct = form.querySelector("[data-lead-direct-contact] a");
  const message = form.querySelector("[data-lead-message]");
  const successActions = form.querySelector("[data-lead-success-actions]");
  const audience = form.elements.namedItem("audience");
  const adultWrap = form.querySelector("[data-adult-confirmation]");
  const adult = form.querySelector('input[name="adultConfirmation"]');
  const startProgram = form.querySelector('input[type="hidden"][name="program"][value=""]');
  if (!submit || !readiness || !direct || !message || !audience || !adultWrap || !adult) return;
  submit.disabled = true;
  const en = document.documentElement.lang === "en";
  const alternatePath = en ? "/start" : "/en/start";
  const languageLink = document.querySelector(`header a.workshopUtility[href="${alternatePath}"]`);
  let ready = false;
  let busy = false;
  const sitekey = form.dataset.leadTurnstileSitekey || "";
  let token = "";
  let widgetId;
  function syncChallenge() {
    submit.disabled = !ready || busy || Boolean(sitekey && !token);
    readiness.hidden = ready && (!sitekey || Boolean(token));
  }
  function resetChallenge() {
    if (!sitekey) return;
    token = "";
    syncChallenge();
    if (widgetId !== undefined) {
      try { window.turnstile.reset(widgetId); } catch (_) { /* direct contact remains available */ }
    }
  }
  function mountChallenge() {
    if (!sitekey) return;
    const container = document.createElement("div");
    form.insertBefore(container, submit);
    const render = () => {
      try {
        widgetId = window.turnstile.render(container, {
          sitekey, action: "lead_submit", size: "flexible",
          "response-field": false,
          callback(value) { token = value; syncChallenge(); },
          "expired-callback"() { token = ""; syncChallenge(); },
          "error-callback"() { token = ""; syncChallenge(); },
          "timeout-callback"() { token = ""; syncChallenge(); },
        });
      } catch (_) { token = ""; syncChallenge(); }
    };
    if (window.turnstile) { render(); return; }
    const script = document.createElement("script");
    script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
    script.async = true;
    script.onload = render;
    script.onerror = () => { token = ""; syncChallenge(); };
    document.head.appendChild(script);
  }
  function syncStartProgram() {
    if (!startProgram) return;
    const path = window.location.pathname;
    if (path !== "/start" && path !== "/en/start") return;
    const values = typeof window.URLSearchParams === "function"
      ? new window.URLSearchParams(window.location.search).getAll("program")
      : [];
    startProgram.value = values.length === 1 && values[0] === "diagnostic" ? "diagnostic" : "";
    if (languageLink) {
      languageLink.href = startProgram.value ? alternatePath + "?program=diagnostic#application-form" : alternatePath;
    }
  }
  function syncAudience() {
    const needed = audience.value === "parent" || audience.value === "teen";
    adultWrap.hidden = !needed;
    adult.required = needed;
    if (!needed) adult.checked = false;
  }
  async function onSubmit(event) {
    event.preventDefault();
    // Covers Enter, requestSubmit and repeated submit events before a render/update.
    if (!ready || busy || (sitekey && !token) || !form.checkValidity()) return;
    busy = true;
    submit.disabled = true;
    form.setAttribute("aria-busy", "true");
    if (successActions) successActions.hidden = true;
    message.textContent = en ? "Sending…" : "Отправляем…";
    message.className = "formMessage";
    try {
      syncStartProgram();
      const data = Object.fromEntries(new FormData(form).entries());
      if (sitekey) data["cf-turnstile-response"] = token;
      const response = await fetch("/api/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      const result = await response.json();
      if (!response.ok || !result || result.ok !== true) throw new Error("send-failed");
      form.reset();
      syncAudience();
      message.textContent = en
        ? "Application sent. We reply within 1–2 business days."
        : "Заявка отправлена. Ответим в течение 1–2 рабочих дней.";
      message.className = "formMessage success";
      if (successActions) successActions.hidden = false;
      window.dispatchEvent(new CustomEvent("asl:lead-event", { detail: { event: "lead_submit_ok" } }));
    } catch (_) {
      if (successActions) successActions.hidden = true;
      message.textContent = en
        ? "Could not send the application. Use a direct contact route below."
        : "Не удалось отправить заявку. Используйте прямой канал связи ниже.";
      message.className = "formMessage error";
      window.dispatchEvent(new CustomEvent("asl:lead-event", { detail: { event: "lead_submit_error" } }));
    } finally {
      busy = false;
      form.setAttribute("aria-busy", "false");
      resetChallenge();
      syncChallenge();
    }
  }
  try {
    syncStartProgram();
    if (languageLink) window.addEventListener("popstate", syncStartProgram);
    if (typeof window.fetch !== "function" || typeof window.FormData !== "function" ||
        typeof Object.fromEntries !== "function") return;
    syncAudience();
    audience.addEventListener("change", syncAudience);
    form.addEventListener("submit", onSubmit);
    form.dataset.leadBound = "true";
    // Enable last: an absent, unparseable, or partially initialized script stays unavailable.
    form.setAttribute("data-lead-state", "ready");
    readiness.hidden = true;
    ready = true;
    mountChallenge();
    syncChallenge();
  } catch (_) {
    ready = false;
    submit.disabled = true;
    readiness.hidden = false;
    form.setAttribute("data-lead-state", "unready");
  }
})();

// Extend the static Start form in the business-pilot release candidate.
(() => {
  "use strict";
  const path = window.location.pathname;
  if (path !== "/start" && path !== "/en/start") return;

  const form = document.querySelector("form#application-form[data-lead-bound='true']");
  const audience = form?.elements.namedItem("audience");
  if (!audience || typeof URLSearchParams !== "function") return;
  const business = audience.querySelector('option[value="business"]');
  const adult = audience.querySelector('option[value="adult"]');
  if (!business || !adult) return;

  const alternate = path === "/start" ? "/en/start" : "/start";
  const languageLink = document.querySelector(
    `header a.workshopUtility[href="${alternate}"], header a.workshopUtility[href^="${alternate}?"]`
  );
  const originalAdultDefault = adult.defaultSelected;
  let manual = false;
  let businessIntent = false;

  function updateLanguageLink() {
    if (!languageLink) return;
    const params = new URLSearchParams(window.location.search);
    const program = params.getAll("program");
    const target = new URLSearchParams();
    if (program.length === 1 && program[0] === "diagnostic") target.set("program", "diagnostic");
    if (businessIntent) target.set("audience", "business");
    const query = target.toString();
    languageLink.href = query ? alternate + "?" + query + "#application-form" : alternate;
  }

  function syncIntent() {
    const values = new URLSearchParams(window.location.search).getAll("audience");
    const next = values.length === 1 && values[0] === "business";
    if (next !== businessIntent) {
      const selection = audience.value;
      businessIntent = next;
      adult.defaultSelected = !next && originalAdultDefault;
      business.defaultSelected = next;
      audience.value = manual ? selection : next ? "business" : "adult";
    }
    updateLanguageLink();
  }

  audience.addEventListener("change", () => { manual = true; });
  form.addEventListener("reset", () => { manual = false; });
  // The base form refreshes its diagnostic language link on submission.
  form.addEventListener("submit", updateLanguageLink);
  window.addEventListener("popstate", syncIntent);
  syncIntent();
})();

import { createHmac } from "node:crypto";
const VERIFY_URL = "https://challenges.cloudflare.com/turnstile/v0/siteverify";
export function turnstileMode(env) {
  const flag = env.LEAD_TURNSTILE_REQUIRED ?? "false";
  if (flag === "false") return { required: false, ready: true };
  const secret = typeof env.LEAD_TURNSTILE_SECRET === "string" ? env.LEAD_TURNSTILE_SECRET.trim() : "";
  return { required: true, ready: flag === "true" && secret.length > 0, secret };
}
export async function verifyTurnstile(token, secret, hostname) {
  if (typeof token !== "string" || !token || token.length > 2048 || /\s/.test(token)) return "rejected";
  try {
    const res = await fetch(VERIFY_URL, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ secret, response: token }), redirect: "error",
      signal: AbortSignal.timeout(3000),
    });
    if (!res.ok) return "unavailable";
    const result = await res.json();
    return result?.success === true && result.hostname === hostname &&
      result.action === "lead_submit" ? "accepted" : "rejected";
  } catch { return "unavailable"; }
}
export function turnstileRequestId(secret, token) {
  // D1 already deduplicates request_id atomically; identical token cannot create a second row.
  const hex = createHmac("sha256", secret).update("lead-turnstile-v1:").update(token).digest("hex");
  return `${hex.slice(0,8)}-${hex.slice(8,12)}-4${hex.slice(13,16)}-8${hex.slice(17,20)}-${hex.slice(20,32)}`;
}

import assert from "node:assert/strict";
import { createHmac, randomUUID } from "node:crypto";
import { afterEach, test } from "node:test";
import { cleanupExpired, handlePublicEvent, handleReceiver, handleRouteRateLimit } from "../src/index.js";

const secret = "0123456789abcdef0123456789abcdef";
const nowMs = Date.parse("2026-09-07T09:00:00.000Z");
const timestamp = String(Math.floor(nowMs / 1000));
const ipToken = createHmac("sha256", secret)
  .update("lead-ip-v1:203.0.113.10")
  .digest("hex");
const realFetch = globalThis.fetch;
afterEach(() => { globalThis.fetch = realFetch; });

function makeDb({ changes = 1, fail = false } = {}) {
  const calls = [];
  const db = {
    calls,
    prepare(sql) {
      const call = { sql, bindings: [] };
      calls.push(call);
      return {
        bind(...bindings) {
          call.bindings = bindings;
          return this;
        },
        async run() {
          if (fail) throw new Error("db failure");
          return { meta: { changes } };
        },
      };
    },
  };
  return db;
}

function makeRateLimiter({ success = true, fail = false } = {}) {
  const calls = [];
  return {
    calls,
    async limit(input) {
      calls.push(input);
      if (fail) throw new Error("rate limiter failure");
      return { success };
    },
  };
}

function basePayload(requestId = randomUUID()) {
  return {
    schema: "ai-skill-lab.lead.v2",
    name: "Robert",
    audience: "adult",
    contact: "@BiTFormer",
    goal: "Build a useful workflow",
    program: "",
    locale: "en",
    privacyConsent: true,
    adultConfirmed: false,
    source: "ai-skill-lab",
    sourcePath: "/start",
    ipToken,
    requestId,
    receivedAt: "2026-09-07T09:00:00.000Z",
  };
}

function signedRequest(payload, opts = {}) {
  const body = opts.body ?? JSON.stringify(payload);
  const requestId = opts.requestId ?? payload.requestId;
  const ts = opts.timestamp ?? timestamp;
  const digest = createHmac("sha256", opts.secret ?? secret).update(`${ts}.${requestId}.${body}`).digest("hex");
  return new Request("https://receiver.example/r101b/lead", {
    method: opts.method ?? "POST",
    headers: {
      "Content-Type": opts.contentType ?? "application/json",
      "X-AI-Skill-Lab-Timestamp": ts,
      "X-AI-Skill-Lab-Request-Id": requestId,
      "X-AI-Skill-Lab-Signature": opts.signature ?? `v1=${digest}`,
      ...(opts.headers || {}),
    },
    body: ["GET", "HEAD"].includes(opts.method) ? undefined : body,
  });
}

async function json(response) {
  return JSON.parse(await response.text());
}

function captureConsole() {
  const entries = [];
  const original = { log: console.log, warn: console.warn, error: console.error };
  for (const level of Object.keys(original)) console[level] = (...args) => entries.push({ level, args });
  return { entries, restore() { Object.assign(console, original); } };
}

function env(db = makeDb(), rateLimiter = makeRateLimiter(), notify = {}) {
  return {
    LEAD_RECEIVER_ENABLED: "true",
    LEAD_WEBHOOK_SECRET: secret,
    DB: db,
    LEAD_RATE_LIMITER: rateLimiter,
    ...notify,
  };
}

test("disabled receiver is fail-closed 404", async () => {
  const response = await handleReceiver(signedRequest(basePayload()), {}, nowMs);
  assert.equal(response.status, 404);
});

test("enabled receiver without secret, D1, or rate limiter binding returns 503", async () => {
  const request = signedRequest(basePayload());
  assert.equal((await handleReceiver(request.clone(), { LEAD_RECEIVER_ENABLED: "true" }, nowMs)).status, 503);
  assert.equal((await handleReceiver(request.clone(), { LEAD_RECEIVER_ENABLED: "true", LEAD_WEBHOOK_SECRET: secret }, nowMs)).status, 503);
  assert.equal((await handleReceiver(request.clone(), { LEAD_RECEIVER_ENABLED: "true", LEAD_WEBHOOK_SECRET: secret, DB: makeDb() }, nowMs)).status, 503);
});

test("wrong path and non-POST are rejected", async () => {
  const payload = basePayload();
  const wrongPath = new Request("https://receiver.example/other", signedRequest(payload));
  assert.equal((await handleReceiver(wrongPath, env(), nowMs)).status, 404);
  const get = signedRequest(payload, { method: "GET" });
  const response = await handleReceiver(get, env(), nowMs);
  assert.equal(response.status, 405);
  assert.equal(response.headers.get("allow"), "POST");
});

test("rejects non-JSON and actual body over 20k", async () => {
  const payload = basePayload();
  assert.equal((await handleReceiver(signedRequest(payload, { contentType: "text/plain" }), env(), nowMs)).status, 415);
  const huge = { ...payload, goal: "x".repeat(21_000) };
  assert.equal((await handleReceiver(signedRequest(huge), env(), nowMs)).status, 413);
});

test("rejects malformed auth headers and timestamp outside replay window", async () => {
  const payload = basePayload();
  assert.equal((await handleReceiver(signedRequest(payload, { signature: "v1=bad" }), env(), nowMs)).status, 401);
  assert.equal((await handleReceiver(signedRequest(payload, { timestamp: String(Number(timestamp) - 301) }), env(), nowMs)).status, 401);
});

test("HMAC binds exact raw body bytes", async () => {
  const payload = basePayload();
  const compact = JSON.stringify(payload);
  const digest = createHmac("sha256", secret).update(`${timestamp}.${payload.requestId}.${compact}`).digest("hex");
  const spaced = JSON.stringify(payload, null, 2);
  const response = await handleReceiver(signedRequest(payload, { body: spaced, signature: `v1=${digest}` }), env(), nowMs);
  assert.equal(response.status, 401);
});

test("valid signed lead passes rate limiter and inserts exactly once with 30-day expiry", async () => {
  const db = makeDb();
  const rateLimiter = makeRateLimiter();
  const payload = basePayload();
  const response = await handleReceiver(signedRequest(payload), env(db, rateLimiter), nowMs);
  assert.equal(response.status, 200);
  assert.deepEqual(await json(response), { ok: true, requestId: payload.requestId });
  assert.equal(response.headers.get("cache-control"), "no-store, max-age=0");
  assert.deepEqual(rateLimiter.calls, [{ key: `lead:${payload.ipToken}` }]);
  assert.equal(db.calls.length, 1);
  assert.match(db.calls[0].sql, /INSERT INTO lead_intake_r101b/);
  assert.match(db.calls[0].sql, /ON CONFLICT\(request_id\) DO NOTHING/);
  assert.equal(db.calls[0].bindings[0], payload.requestId);
  assert.equal(db.calls[0].bindings[1], payload.receivedAt);
  assert.equal(db.calls[0].bindings[2], "2026-10-07T09:00:00.000Z");
  assert.equal(db.calls[0].bindings[13], "/start");
  assert.equal(db.calls[0].bindings.length, 14);
  assert.equal(db.calls[0].bindings.includes(payload.ipToken), false);
});

test("notification is skipped when Telegram secrets are absent", async () => {
  const db = makeDb();
  let externalCalls = 0;
  globalThis.fetch = async () => { externalCalls += 1; throw new Error("unexpected fetch"); };
  const payload = basePayload();
  const response = await handleReceiver(signedRequest(payload), env(db), nowMs);
  assert.equal(response.status, 200);
  assert.equal(db.calls.length, 1);
  assert.equal(externalCalls, 0);
});

test("successful Telegram notification is metadata-only and scheduled after insert", async () => {
  const db = makeDb();
  const calls = [];
  globalThis.fetch = async (url, init) => { calls.push({ url, init }); return new Response("{}", { status: 200 }); };
  const payload = { ...basePayload(), sourcePath: "/private-looking/path@example.com" };
  const pending = [];
  const ctx = { waitUntil(promise) { pending.push(promise); } };
  const response = await handleReceiver(signedRequest(payload), env(db, makeRateLimiter(), {
    LEAD_NOTIFY_BOT_TOKEN: "bot-token-secret",
    LEAD_NOTIFY_CHAT_ID: "123456",
  }), nowMs, ctx);
  assert.equal(response.status, 200);
  assert.equal(db.calls.length, 1);
  assert.equal(pending.length, 1);
  await pending[0];
  assert.equal(calls.length, 1);
  assert.match(calls[0].url, /^https:\/\/api\.telegram\.org\/bot[^/]+\/sendMessage$/);
  const body = JSON.parse(calls[0].init.body);
  assert.equal(body.chat_id, "123456");
  for (const expected of [payload.requestId, payload.receivedAt, payload.audience, payload.locale]) assert.equal(body.text.includes(expected), true);
  for (const forbidden of [payload.name, payload.contact, payload.goal, payload.program, payload.sourcePath, payload.ipToken, "bot-token-secret"].filter(Boolean)) {
    assert.equal(body.text.includes(forbidden), false, forbidden);
  }
});

test("Telegram failure never rolls back an inserted lead", async () => {
  for (const mode of ["http", "throw"]) {
    const db = makeDb();
    globalThis.fetch = async () => {
      if (mode === "throw") throw new Error("telegram unavailable");
      return new Response("{}", { status: 500 });
    };
    const payload = basePayload();
    const response = await handleReceiver(signedRequest(payload), env(db, makeRateLimiter(), {
      LEAD_NOTIFY_BOT_TOKEN: "bot-token-secret", LEAD_NOTIFY_CHAT_ID: "123456",
    }), nowMs);
    assert.equal(response.status, 200);
    assert.equal(db.calls.length, 1);
  }
});

test("receiver events correlate insert without logging lead fields or HMAC material", async () => {
  const audit = captureConsole();
  try {
    const payload = basePayload();
    const response = await handleReceiver(signedRequest(payload), env(), nowMs);
    assert.equal(response.status, 200);
    const inserted = audit.entries.map((entry) => entry.args[0]).find((record) => record.event === "inserted");
    assert.deepEqual(inserted, {
      schema: "ai-skill-lab.intake-event.v1",
      component: "receiver",
      event: "inserted",
      requestId: payload.requestId,
      status: 200,
    });
    const serialized = JSON.stringify(audit.entries);
    for (const forbidden of [payload.name, payload.contact, payload.goal, payload.ipToken, secret, "v1="]) {
      assert.equal(serialized.includes(forbidden), false, forbidden);
    }
  } finally {
    audit.restore();
  }
});

test("rate limiter rejection returns 429 before D1 write", async () => {
  const db = makeDb();
  const rateLimiter = makeRateLimiter({ success: false });
  const response = await handleReceiver(signedRequest(basePayload()), env(db, rateLimiter), nowMs);
  assert.equal(response.status, 429);
  assert.equal(response.headers.get("retry-after"), "60");
  assert.deepEqual(await json(response), { ok: false, error: "Too many requests" });
  assert.deepEqual(rateLimiter.calls, [{ key: `lead:${ipToken}` }]);
  assert.equal(db.calls.length, 0);
});

test("rate limiter failure returns generic 503 before D1 write", async () => {
  const db = makeDb();
  const rateLimiter = makeRateLimiter({ fail: true });
  const response = await handleReceiver(signedRequest(basePayload()), env(db, rateLimiter), nowMs);
  assert.equal(response.status, 503);
  assert.deepEqual(await json(response), { ok: false, error: "Receiver unavailable" });
  assert.deepEqual(rateLimiter.calls, [{ key: `lead:${ipToken}` }]);
  assert.equal(db.calls.length, 0);
});

test("malformed rate-limiter decisions are unavailable and cannot reach D1", async () => {
  const decisions = [
    undefined, null, {}, true, false,
    { success: undefined }, { success: null },
    { success: "true" }, { success: "false" }, { success: "" },
    { success: 1 }, { success: 0 }, { success: [] }, { success: {} },
    { success: new Boolean(true) },
    Object.defineProperty({}, "success", { get() { throw new Error("fixture"); } }),
  ];
  for (const decision of decisions) {
    const db = makeDb();
    const calls = [];
    const rateLimiter = { async limit(input) { calls.push(input); return decision; } };
    const payload = {
      ...basePayload("11111111-2222-4333-8444-555555555555"),
      name: "QA only", contact: "qa@example.invalid", goal: "",
    };
    const audit = captureConsole();
    try {
      const response = await handleReceiver(signedRequest(payload), env(db, rateLimiter), nowMs);
      assert.equal(response.status, 503);
      assert.deepEqual(await json(response), { ok: false, error: "Receiver unavailable" });
      assert.deepEqual(calls, [{ key: `lead:${ipToken}` }]);
      assert.equal(db.calls.length, 0);
      assert.deepEqual(audit.entries, [{
        level: "error",
        args: [{ schema: "ai-skill-lab.intake-event.v1", component: "receiver",
          event: "rate_limit_error", requestId: payload.requestId, status: 503 }],
      }]);
    } finally { audit.restore(); }
  }
});


function signedRateBoundaryRequest(kind) {
  const requestId = "11111111-2222-4333-8444-555555555555";
  const publicEvent = kind === "event";
  const payload = publicEvent
    ? { schema: "ai-skill-lab.public-event.v1", requestId, ipToken,
        occurredAt: new Date(nowMs).toISOString(), event: "cal_click", page: "/start", locale: "en" }
    : { schema: "ai-skill-lab.route-rate.v1", requestId, ipToken, hourlyLimit: 5, dailyLimit: 40 };
  const body = JSON.stringify(payload);
  const domain = publicEvent ? "public-event-v1" : "route-rate-v1";
  const digest = createHmac("sha256", secret).update(`${domain}.${timestamp}.${requestId}.${body}`).digest("hex");
  const signatureHeader = publicEvent ? "X-AI-Skill-Lab-Public-Event-Signature" : "X-AI-Skill-Lab-Route-Signature";
  return new Request(publicEvent ? "https://receiver.example/e3/event" : "https://receiver.example/r159/route-limit", {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-AI-Skill-Lab-Timestamp": timestamp,
      "X-AI-Skill-Lab-Request-Id": requestId, [signatureHeader]: `v1=${digest}` },
    body,
  });
}

for (const [kind, handler, unavailable] of [
  ["event", handlePublicEvent, "Event counter unavailable"],
  ["route", handleRouteRateLimit, "Rate gate unavailable"],
]) {
  test(`${kind}: only exact boolean rate decisions pass the existing coarse gate`, async () => {
    const malformed = [
      undefined, null, {}, true, false, { success: undefined }, { success: null },
      { success: "true" }, { success: "false" }, { success: "" },
      { success: 1 }, { success: 0 }, { success: [] }, { success: {} },
      { success: new Boolean(true) },
      Object.defineProperty({}, "success", { get() { throw new Error("fixture"); } }),
    ];
    for (const [decision, reject, expected] of [
      ...malformed.map(decision => [decision, false, 503]),
      [null, true, 503], [{ success: false }, false, 429], [{ success: true }, false, 200],
    ]) {
      const db = makeDb();
      const calls = [];
      const limiter = { async limit(input) {
        calls.push(input);
        if (reject) throw new Error("fixture");
        return decision;
      } };
      const audit = captureConsole();
      try {
        const response = await handler(signedRateBoundaryRequest(kind),
          env(db, limiter, { ROUTE_RATE_LIMIT_ENABLED: "true" }), nowMs);
        assert.equal(response.status, expected);
        assert.deepEqual(calls, [{ key: `${kind}:${ipToken}` }]);
        assert.equal(db.calls.length, expected === 200 ? 1 : 0);
        assert.equal(response.headers.get("retry-after"), expected === 429 ? "60" : null);
        if (expected === 503) assert.deepEqual(await json(response), { ok: false, error: unavailable });
        if (kind === "route" && expected === 503) {
          assert.deepEqual(audit.entries, [{ level: "error", args: [{
            schema: "ai-skill-lab.intake-event.v1", component: "receiver",
            event: "route_rate_binding_error", requestId: "11111111-2222-4333-8444-555555555555", status: 503,
          }] }]);
        }
        if (kind === "event") assert.deepEqual(audit.entries, []);
      } finally { audit.restore(); }
    }
  });
}

test("route keeps the independent D1 quota after a valid true coarse decision", async () => {
  const db = makeDb({ changes: 0 });
  const rateLimiter = makeRateLimiter({ success: true });
  const audit = captureConsole();
  try {
    const response = await handleRouteRateLimit(signedRateBoundaryRequest("route"),
      env(db, rateLimiter, { ROUTE_RATE_LIMIT_ENABLED: "true" }), nowMs);
    assert.equal(response.status, 429);
    assert.equal(response.headers.get("retry-after"), "3600");
    assert.equal(db.calls.length, 1);
    assert.deepEqual(rateLimiter.calls, [{ key: `route:${ipToken}` }]);
  } finally { audit.restore(); }
});

test("duplicate request id returns 409 without a second operation", async () => {
  const db = makeDb({ changes: 0 });
  const payload = basePayload();
  const response = await handleReceiver(signedRequest(payload), env(db), nowMs);
  assert.equal(response.status, 409);
  assert.deepEqual(await json(response), { ok: false, error: "Duplicate request" });
  assert.equal(db.calls.length, 1);
});

test("invalid payload is rejected before rate limiter and D1 write", async () => {
  const db = makeDb();
  const rateLimiter = makeRateLimiter();
  const payload = { ...basePayload(), privacyConsent: false };
  const response = await handleReceiver(signedRequest(payload), env(db, rateLimiter), nowMs);
  assert.equal(response.status, 400);
  assert.equal(rateLimiter.calls.length, 0);
  assert.equal(db.calls.length, 0);
});

test("missing or malformed IP token is rejected before rate limiter and D1 write", async () => {
  for (const payload of [
    { ...basePayload(), ipToken: undefined },
    { ...basePayload(), ipToken: "not-a-token" },
  ]) {
    const db = makeDb();
    const rateLimiter = makeRateLimiter();
    const response = await handleReceiver(signedRequest(payload), env(db, rateLimiter), nowMs);
    assert.equal(response.status, 400);
    assert.equal(rateLimiter.calls.length, 0);
    assert.equal(db.calls.length, 0);
  }
});

test("kids programs require parent audience and adult confirmation", async () => {
  for (const payload of [
    { ...basePayload(), program: "kids-creator", audience: "adult", adultConfirmed: true },
    { ...basePayload(), program: "kids-creator", audience: "parent", adultConfirmed: false },
  ]) {
    const db = makeDb();
    assert.equal((await handleReceiver(signedRequest(payload), env(db), nowMs)).status, 400);
    assert.equal(db.calls.length, 0);
  }
});

test("D1 failure returns generic 503", async () => {
  const response = await handleReceiver(signedRequest(basePayload()), env(makeDb({ fail: true })), nowMs);
  assert.equal(response.status, 503);
  assert.deepEqual(await json(response), { ok: false, error: "Receiver unavailable" });
});

test("rate-limit outcome event contains only correlation and status", async () => {
  const audit = captureConsole();
  try {
    const payload = basePayload();
    const response = await handleReceiver(signedRequest(payload), env(makeDb(), makeRateLimiter({ success: false })), nowMs);
    assert.equal(response.status, 429);
    const event = audit.entries.map((entry) => entry.args[0]).find((record) => record.event === "rate_limited");
    assert.deepEqual(event, {
      schema: "ai-skill-lab.intake-event.v1",
      component: "receiver",
      event: "rate_limited",
      requestId: payload.requestId,
      status: 429,
    });
  } finally {
    audit.restore();
  }
});

test("cleanup is disabled by default and deletes expired rows only when enabled", async () => {
  const disabledDb = makeDb();
  assert.deepEqual(await cleanupExpired({ DB: disabledDb }, nowMs), { skipped: true });
  assert.equal(disabledDb.calls.length, 0);

  const db = makeDb();
  await cleanupExpired({ LEAD_RECEIVER_ENABLED: "true", DB: db }, nowMs);
  assert.equal(db.calls.length, 1);
  assert.equal(db.calls[0].sql, "DELETE FROM lead_intake_r101b WHERE expires_at <= ?");
  assert.deepEqual(db.calls[0].bindings, ["2026-09-07T09:00:00.000Z"]);
});

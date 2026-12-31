// Run from the repository root. Every fetch is replaced before handleLead runs.
import { test } from "node:test";
import assert from "node:assert/strict";
import { handleLead } from "../api/lead.js";
const verify = "https://challenges.cloudflare.com/turnstile/v0/siteverify";
const webhook = "https://receiver.invalid/lead";
const valid = {success:true, hostname:"aiskillab.work", action:"lead_submit"};
const token = "qa-only-token";
const env = {
  LEAD_INGRESS_ENABLED:"true", LEAD_ALLOWED_ORIGINS:"https://aiskillab.work",
  LEAD_WEBHOOK_URL:webhook, LEAD_WEBHOOK_SECRET:"qa-only-32-byte-example-never-use-in-reality",
  LEAD_LEGAL_OPERATOR_NAME:"Example", LEAD_LEGAL_JURISDICTION:"Example",
  LEAD_PRIVACY_CONTACT:"qa@example.invalid", LEAD_RETENTION_DAYS:"30",
  LEAD_RATE_LIMIT_READY:"true", LEAD_TURNSTILE_REQUIRED:"true",
  LEAD_TURNSTILE_SECRET:"qa-only-widget-secret"
};
async function exercise(t, provider, path="/start", override={}, internal={}, response=token) {
  const trace=[], logs=[], http=[];
  for(const level of ["log","warn","error"]) t.mock.method(console,level,(...args)=>{
    logs.push(args); trace.push(args[0]?.event);
  });
  t.mock.method(globalThis,"fetch",async (url, options)=>{
    const dest=String(url);
    http.push({dest,options});
    trace.push(dest);
    if(dest===verify) return provider();
    if(dest===webhook) return Response.json({ok:true});
    throw new Error("Unexpected destination");
  });
  const input={name:"QAOnlyName",contact:"qa-person@example.invalid",audience:"adult",
    locale:path.startsWith("/en/")?"en":"ru",privacyConsent:"yes",sourcePath:path,
    "cf-turnstile-response":response};
  const req=new Request("https://ingress.invalid/api/lead", {method:"POST",
    headers:{Origin:"https://aiskillab.work","Content-Type":"application/json",
      "X-Forwarded-For":"203.0.113.11"},body:JSON.stringify(input)});
  const res=await handleLead(req,{...env,...override},internal);
  const data=await res.json();
  for(const privateValue of [token,env.LEAD_TURNSTILE_SECRET,env.LEAD_WEBHOOK_SECRET,
      input.name,input.contact,"203.0.113.11"]) {
    assert.ok(!JSON.stringify([logs,data]).includes(privateValue),"sensitive output");
  }
  return {status:res.status,trace,logs,http,data};
}
for(const path of ["/start","/en/start","/matcher","/en/matcher"]) {
  test(path+" verifies before forwarding with a separate receipt",async t=>{
    const r=await exercise(t,()=>Response.json(valid),path);
    assert.equal(r.status,200);
    assert.deepEqual(r.trace,[verify,"turnstile_verified","forward_start",webhook,"forward_ok"]);
    const [v,w]=r.http;
    assert.equal(v.options.method,"POST");
    assert.equal(v.options.redirect,"error");
    assert.ok(v.options.signal instanceof AbortSignal);
    assert.deepEqual(JSON.parse(v.options.body),{secret:env.LEAD_TURNSTILE_SECRET,response:token});
    assert.equal(JSON.parse(w.options.body).sourcePath,path);
    assert.ok(!JSON.stringify(w.options).includes(token));
    assert.ok(!w.options.body.includes("cf-turnstile-response"));
    assert.ok(!w.options.body.includes(env.LEAD_TURNSTILE_SECRET));
    assert.ok(r.data.requestId);
    assert.deepEqual(r.logs[0],[{schema:"ai-skill-lab.intake-event.v1",component:"ingress",
      event:"turnstile_verified",requestId:r.data.requestId}]);
    assert.equal(r.logs[1][0].requestId,r.data.requestId);
  });
}
for(const [label,code,provider] of [
  ["non-2xx with positive JSON",503,()=>Response.json(valid,{status:503})],
  ["malformed JSON",503,()=>new Response("{")],
  ["provider timeout",503,()=>{throw new DOMException("test","TimeoutError")}],
  ["not a boolean",403,()=>Response.json({...valid,success:"true"})],
  ["missing action",403,()=>Response.json({success:true,hostname:valid.hostname})],
  ["missing hostname",403,()=>Response.json({success:true,action:valid.action})],
  ["expired or duplicate",403,()=>Response.json({success:false,"error-codes":["timeout-or-duplicate"]})]
]) test(label+" cannot emit a receipt or forward",async t=>{
  const r=await exercise(t,provider);
  assert.equal(r.status,code);
  assert.deepEqual(r.trace,[verify]);
});
test("no token no provider no receipt",async t=>{
  const r=await exercise(t,()=>Response.json(valid),"/start",{},{},"");
  assert.equal(r.status,403);
  assert.deepEqual(r.trace,[]);
});
for(const mode of ["off","trusted Telegram"]) test(mode+" does not claim verification",async t=>{
  const internal=mode==="off"?{}:{acceptDuplicate:true,requestId:"12345678-1234-4234-8234-123456789abc",ipToken:"a".repeat(64)};
  const r=await exercise(t,()=>Response.json(valid),"/start",mode==="off"?{LEAD_TURNSTILE_REQUIRED:"false"}:{},internal,"");
  assert.equal(r.status,200);
  assert.deepEqual(r.trace,["forward_start",webhook,"forward_ok"]);
});

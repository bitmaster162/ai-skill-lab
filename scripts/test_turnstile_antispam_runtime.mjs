// Offline synthetic form/Turnstile acceptance. No browser or live requests.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';

const proof = spawnSync('python', ['-B','-c',
  "import sys;sys.path.insert(0,'scripts');from adult_analytics_lineage import turnstile_current as r;r.verify()"],
  {encoding:'utf8',timeout:30000});
assert.equal(proof.status,0,'exact successor proof is required');
const config = JSON.parse(fs.readFileSync('deploy/live/vercel.json'));
const defaultSource = '/((?!(?:start|en/start|matcher|en/matcher)$).*)';
const routes = ['/start','/en/start','/matcher','/en/matcher'];
const cspFor = source => config.headers.find(h=>h.source===source).headers.find(h=>h.key.toLowerCase()==='content-security-policy').value;
const globalCsp = cspFor(defaultSource);
const sitekey = p => fs.readFileSync('deploy/live'+p+'.html','utf8').match(/data-lead-turnstile-sitekey="([^"]+)"/)?.[1];
const cf = 'https://challenges.cloudflare.com';
const parse = s=>Object.fromEntries(s.split(';').map(x=>x.trim().split(/\s+/)).filter(x=>x[0]).map(([k,...v])=>[k,v]));
function hasExactSource(explicit, fallback) {
  const sources = explicit ?? fallback;
  return Array.isArray(sources) && sources.some(source => source === cf);
}
// Exact CSP source tokens only; no substring host lookalikes or missing directives.
assert.equal(hasExactSource([cf], undefined), true);
assert.equal(hasExactSource(undefined, [cf]), true);
assert.equal(hasExactSource([], [cf]), false);
assert.equal(hasExactSource(undefined, undefined), false);
assert.equal(hasExactSource("https://evil.invalid/" + cf, undefined), false);
assert.equal(hasExactSource(["https://evil.invalid/" + cf], undefined), false);
assert.equal(hasExactSource([cf + ".evil.invalid"], undefined), false);
function allowsChallenge(path, mode) {
  // The combined mode is an explicit restrictive negative control, not the
  // proposed disjoint configuration. Browser semantics still require preview.
  const policies=(mode==='combined'?[globalCsp,cspFor(path)]:[cspFor(path)]).map(parse);
  return policies.every(d=>hasExactSource(d['script-src'],d['default-src'])&&hasExactSource(d['frame-src'],d['default-src']));
}
class Element {
  constructor(value='') {
    Object.assign(this,{value,checked:false,required:false,hidden:false,disabled:false,textContent:'',className:'',dataset:{},attrs:{}});
    this.handlers = new Map();
  }
  addEventListener(type,fn) {const list=this.handlers.get(type)||[];list.push(fn);this.handlers.set(type,list);}
  async trigger(type) {for(const fn of this.handlers.get(type)||[]) await fn({preventDefault(){},target:this});}
  setAttribute(k,v) {this.attrs[k]=v;if(k==='data-lead-state')this.dataset.leadState=v;}
  appendChild() {} remove() {} select() {}
}
const tick = ()=>new Promise(resolve=>setImmediate(resolve));
function installMock(ctx,path,mode) {
  const s={opts:null,resets:0,removes:0,mounts:0,scriptLoads:0};
  const api={render(c,o){assert(c);s.mounts++;s.opts=o;return 0;},reset(){s.resets++;},remove(){s.removes++;}};
  ctx.document.head={appendChild(el){
    s.scriptLoads++;
    assert.equal(el.src,cf+'/turnstile/v0/api.js?render=explicit');
    if(allowsChallenge(path,mode)&&mode!=='unavailable'){ctx.turnstile=api;el.onload();}
    else el.onerror();
  }};
  return s;
}
function start(path,mode) {
  const posts=[],events=[];
  const submit=new Element(),readiness=new Element(),direct=new Element(),message=new Element(),success=new Element(),audience=new Element('adult'),adultWrap=new Element(),adult=new Element(),startProgram=new Element(),form=new Element();
  form.dataset.leadTurnstileSitekey=sitekey(path);
  form.elements={namedItem:n=>n==='audience'?audience:null};
  form.insertBefore=(a,b)=>assert.equal(b,submit);
  form.checkValidity=()=>true;form.reset=()=>{};
  const selectors={'button[type="submit"]':submit,'[data-lead-readiness]':readiness,'[data-lead-direct-contact] a':direct,'[data-lead-message]':message,'[data-lead-success-actions]':success,'[data-adult-confirmation]':adultWrap,'input[name="adultConfirmation"]':adult,'input[type="hidden"][name="program"][value=""]':startProgram};
  form.querySelector=s=>selectors[s]||null;audience.querySelector=()=>null;
  const locale=path.startsWith('/en')?'en':'ru';
  const ctx={document:{documentElement:{lang:locale},querySelector:s=>s==='form#application-form'?form:null,createElement:()=>new Element()},location:{pathname:path,search:''},URLSearchParams,
    FormData:class{*entries(){yield* Object.entries({name:'Synthetic',contact:'qa@example.invalid',locale,audience:'adult',privacyConsent:'yes'});}},
    fetch:async(url,opts)=>{assert.equal(url,'/api/lead');posts.push(JSON.parse(opts.body));return{ok:true,json:async()=>({ok:true})};},
    CustomEvent:class{constructor(type,init){this.type=type;this.detail=init.detail;}},dispatchEvent:e=>events.push(e),addEventListener(){},console};
  ctx.window=ctx;const mock=installMock(ctx,path,mode);
  vm.runInNewContext(fs.readFileSync('deploy/live/lead-form-runtime.js','utf8'),ctx);
  return {submit,readiness,direct,posts,mock,form,events,send:()=>form.trigger('submit')};
}
function matcher(path,mode) {
  const byId=new Map(),options=[];
  for(const [kind,values] of Object.entries({audience:['adult'],goal:['research'],depth:['intro']}))for(const v of values){const e=new Element();e.dataset={kind,value:v};options.push(e);}
  const goal=new Element('Synthetic goal'),run=new Element(),output=new Element();
  output.dataset.leadTurnstileSitekey=sitekey(path);
  byId.set('matcher-goal',goal);byId.set('matcher-run',run);byId.set('matcher-output',output);
  let html='';
  Object.defineProperty(output,'innerHTML',{get:()=>html,set(v){
    html=v;
    for(const k of [...byId.keys()]) if(k.startsWith('matcher-lead-')||['mreset','mcopy'].includes(k)) byId.delete(k);
    for(const m of v.matchAll(/id="([^"]+)"/g)) byId.set(m[1],new Element());
  }});
  const posts=[];
  const ctx={document:{documentElement:{lang:path.startsWith('/en')?'en':'ru'},
      getElementById:id=>byId.get(id)||null,querySelectorAll:s=>s==='.mopt'?options:options.filter(e=>s.includes(e.dataset.kind)),createElement:()=>new Element()},
    navigator:{clipboard:{writeText:async()=>{}}},console,
    fetch:async(url,opts)=>{if(url==='/api/route')return{ok:false,json:async()=>null};assert.equal(url,'/api/lead');posts.push(JSON.parse(opts.body));return{ok:true,json:async()=>({ok:true})};},setTimeout,clearTimeout};
  ctx.window=ctx;const mock=installMock(ctx,path,mode);
  vm.runInNewContext(fs.readFileSync('deploy/live/matcher-v2.js','utf8'),ctx);
  return {posts,mock,async init(){
    for(const e of options)await e.trigger('click');
    await goal.trigger('input');await run.trigger('click');await tick();
    byId.get('matcher-lead-name').value='Synthetic';
    byId.get('matcher-lead-contact').value='qa@example.invalid';
    byId.get('matcher-lead-consent').checked=true;
    this.submit=byId.get('matcher-lead-submit');
    this.send=()=>byId.get('matcher-lead-form').trigger('submit');
  }};
}
let checks=0;
for(const path of routes) {
  assert(sitekey(path));
  const html=fs.readFileSync('deploy/live'+path+'.html','utf8');
  assert(/href="(?:https:\/\/t\.me\/|mailto:|https:\/\/wa\.me\/)/.test(html),'direct contact remains in document');
  for(const mode of ['single','combined','unavailable']) {
    const f=path.endsWith('start')?start(path,mode):matcher(path,mode);
    if(f.init) await f.init();
    assert(f.submit.disabled,'disabled before valid');
    await f.send();assert.equal(f.posts.length,0);
    if(mode==='single') {
      assert(f.mock.opts);assert.equal(f.mock.opts.action,'lead_submit');
      assert.equal(f.mock.opts['response-field'],false);
      f.mock.opts.callback('synthetic-expired');assert(!f.submit.disabled);
      f.mock.opts['expired-callback']();assert(f.submit.disabled);
      await f.send();assert.equal(f.posts.length,0);
      f.mock.opts.callback('synthetic-fresh');assert(!f.submit.disabled);
      await f.send();assert.equal(f.posts.length,1);
      assert.equal(f.posts[0]['cf-turnstile-response'],'synthetic-fresh');
      assert(f.submit.disabled);assert.equal(f.mock.resets,1);
      await f.send();assert.equal(f.posts.length,1);
    } else {
      await tick();assert.equal(f.mock.opts,null);assert(f.submit.disabled);
      await f.send();assert.equal(f.posts.length,0);
      if(f.direct)assert.equal(f.direct.hidden,false);
    }
    console.log('PASS',path,mode,'render',f.mock.mounts,'mock_posts',f.posts.length,'reset',f.mock.resets);
    checks++;
  }
}
console.log('TURNSTILE_RUNTIME_VM_PASS cases='+checks+' live_network_calls=0 browser_preview=HOLD');

#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {verifySiteA2FormRuntime} from './site_a2_form_runtime_dispatch.mjs';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const rawManifest=fs.readFileSync(path.join(root,'deploy/live/_release.json'));
const manifest=JSON.parse(rawManifest.toString('utf8'));
if (typeof manifest.release_id === 'string' && manifest.release_id.startsWith('AISL_LT10_CLOSED_PREVIEW_')) {
  await import('./site_form_runtime_r3.mjs');
  process.exit(0);
}
if (['SITE_FORM_METADATA_R31_POST_R7C_LOCAL_20261016',
     'SITE_FORM_METADATA_R31_POST_R7C_SITEMAP_20261016_LOCAL_R2'].includes(manifest.patch_id)) {
  if (manifest.release_id !== 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'
      || createHash('sha256').update(rawManifest).digest('hex')
         !== (manifest.patch_id === 'SITE_FORM_METADATA_R31_POST_R7C_SITEMAP_20261016_LOCAL_R2'
           ? 'fc57c61c7ac502644665f7cc06152f43fb0b5d7f67827eb6fd4b12aadfc83f37'
           : 'c9c1ffa4a227a4ed324901c7bb6019e16dcf28722fc70c72e70badfb22752505'))
    throw new Error('Post-R7C candidate identity mismatch');
  execFileSync('python',['-B','scripts/site_r31_post_r7c_profile.py'],{
    cwd:root,timeout:60000,stdio:'pipe'
  });
  await import('./site_form_runtime_r3.mjs');
  process.exit(0);
}
// Exact versioned method successor reuses the unchanged R3 form runtime,
 // but requires the full 108-file static SHA/parent/lineage proof first.
const { isVerifiedMethodLineage } = await import('./seo_method_static_node_gate_r1.mjs');
if (isVerifiedMethodLineage(root)) {
  await import('./site_form_runtime_r3.mjs');
  process.exit(0);
}
if (manifest.patch_id === 'SITE_A1_A2_R2_20261026_DRAFT_REVIEW') {
  const admission=fs.readFileSync(path.join(root,'data/SITE_A1_A2_R2_METADATA_SUCCESSOR_ADMISSION_V2_20261026.json'));
  verifySiteA2FormRuntime(rawManifest,admission);
  execFileSync('python',['-B','scripts/site_a1_a2_r2_successor.py'],{
    cwd:root,timeout:60000,stdio:'pipe'
  });
  await import('./site_form_runtime_r3.mjs');
  process.exit(0);
}
const js=fs.readFileSync(path.join(root,'deploy/live/start-brief.js'),'utf8');

class E{
  constructor(value=''){this.value=value;this.checked=false;this.required=false;this.hidden=false;this.disabled=false;this.textContent='';this.className='';this.listeners=new Map()}
  addEventListener(t,f){this.listeners.set(t,f)}
  async trigger(t){const f=this.listeners.get(t);if(f)await f({preventDefault(){}})}
}
class Wrap extends E{
  constructor(input){super();this.input=input}
  querySelector(s){return s==='input[name="adultConfirmation"]'?this.input:null}
}
class Form{
  constructor(locale,audience='adult'){
    this.locale=locale;this.listeners=new Map();this.elements={audience:new E(audience)};
    this.adult=new E();this.adultWrap=new Wrap(this.adult);this.message=new E();
    this.successActions=new E();this.successActions.hidden=true;this.submitButton=new E();
    this.privacy=new E();this.privacy.checked=true;
    this.data={name:'Test Adult',contact:'adult@example.net',goal:'Test goal',program:'',sourcePath:locale==='en'?'/en/start':'/start',website:''};
  }
  addEventListener(t,f){this.listeners.set(t,f)}
  querySelector(s){
    if(s==='[data-adult-confirmation]')return this.adultWrap;
    if(s==='[data-lead-message]')return this.message;
    if(s==='[data-lead-success-actions]')return this.successActions;
    if(s==='button[type="submit"]')return this.submitButton;
    return null;
  }
  reset(){this.elements.audience.value='adult';this.adult.checked=false;this.privacy.checked=false}
  async submit(){await this.listeners.get('submit')?.({preventDefault(){}})}
}
class FD{
  constructor(form){this.form=form}
  *entries(){
    const f=this.form;
    for(const [k,v] of Object.entries({locale:f.locale,program:f.data.program,sourcePath:f.data.sourcePath,name:f.data.name,audience:f.elements.audience.value,contact:f.data.contact,goal:f.data.goal,website:f.data.website}))yield[k,v];
    if(f.privacy.checked)yield['privacyConsent','yes'];
    if(f.adult.checked)yield['adultConfirmation','yes'];
  }
}
async function run({locale='en',audience='adult',adult=false,responseOk=true}){
  const form=new Form(locale,audience);form.adult.checked=adult;const calls=[];
  const document={documentElement:{lang:locale},referrer:'',body:{appendChild(){}},querySelector(s){return s==='#application-form'?form:null},querySelectorAll(){return[]},createElement(){return new E()},execCommand(){return true}};
  const navigator={clipboard:{async writeText(){}}};
  const location={origin:'https://aiskillab.work',pathname:locale==='en'?'/en/start':'/start'};
  const fetch=async(url,opts)=>{calls.push({url,opts});return responseOk?{ok:true,async json(){return{ok:true,requestId:'test'}}}:{ok:false,async json(){return{ok:false,error:'Request rejected'}}}};
  const events=[];
  class CustomEvent{constructor(type,init={}){this.type=type;this.detail=init.detail}}
  const ctx={document,navigator,location,URL,FormData:FD,fetch,CustomEvent,dispatchEvent(event){events.push(event);return true},setTimeout(){return 1},clearTimeout(){},console};ctx.window=ctx;
  vm.runInNewContext(js,ctx,{filename:'start-brief.js',timeout:1000});
  if(calls.length!==0)throw new Error('network call during load');
  return{form,calls,events,submit:()=>form.submit()};
}

let checks=0;
const adult=await run({locale:'en'});
if(!adult.form.adultWrap.hidden||adult.form.adult.required)throw new Error('adult confirmation must be dormant for adult');checks+=2;
if(!adult.form.successActions.hidden)throw new Error('success actions visible before submit');checks++;
await adult.submit();
if(adult.calls.length!==1)throw new Error('adult submit count');
const a=adult.calls[0];
if(a.url!=='/api/lead'||a.opts.method!=='POST'||a.opts.headers['Content-Type']!=='application/json')throw new Error('adult request route/method/header');
const ab=JSON.parse(a.opts.body);
for(const [k,v] of Object.entries({locale:'en',sourcePath:'/en/start',audience:'adult',privacyConsent:'yes'}))if(ab[k]!==v)throw new Error(`adult body ${k}`);
if('adultConfirmation'in ab)throw new Error('adult confirmation leaked into adult body');
if(adult.form.message.textContent!=='Application sent. We reply within 1–2 business days.')throw new Error('adult success feedback');
if(adult.form.successActions.hidden)throw new Error('adult success actions hidden');
if(adult.events.length!==1||adult.events[0].type!=='asl:lead-event'||adult.events[0].detail?.event!=='lead_submit_ok')throw new Error('adult success event');
checks+=9;

const parent=await run({locale:'ru',audience:'parent',adult:true});
if(parent.form.adultWrap.hidden||!parent.form.adult.required)throw new Error('parent adult confirmation not required');checks+=2;
await parent.submit();
if(parent.calls.length!==1)throw new Error('parent submit count');
const pb=JSON.parse(parent.calls[0].opts.body);
for(const [k,v] of Object.entries({locale:'ru',sourcePath:'/start',audience:'parent',privacyConsent:'yes',adultConfirmation:'yes'}))if(pb[k]!==v)throw new Error(`parent body ${k}`);
if(parent.form.message.textContent!=='Заявка отправлена. Ответим в течение 1–2 рабочих дней.')throw new Error('parent success feedback');
if(parent.form.successActions.hidden)throw new Error('parent success actions hidden');
if(parent.events.length!==1||parent.events[0].detail?.event!=='lead_submit_ok')throw new Error('parent success event');
checks+=9;

const fail=await run({locale:'en',responseOk:false});
await fail.submit();
if(fail.calls.length!==1)throw new Error('failure submit count');
if(!fail.form.message.textContent.includes('Could not send the application'))throw new Error('safe failure feedback');
if(fail.form.submitButton.disabled)throw new Error('submit stayed disabled');
if(!fail.form.successActions.hidden)throw new Error('failure exposed success actions');
if(fail.events.length!==1||fail.events[0].detail?.event!=='lead_submit_error')throw new Error('failure event');
checks+=5;

console.log(`public_form_runtime_checks=${checks} cases=3 fetch_calls=${adult.calls.length+parent.calls.length+fail.calls.length}`);
console.log('PUBLIC_FORM_RUNTIME_PASS');

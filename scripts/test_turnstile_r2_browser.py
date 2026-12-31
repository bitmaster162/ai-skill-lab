"""Offline Playwright regression. Run with python -B scripts/test_turnstile_r2_browser.py from repo root."""
import os, json, shutil
from playwright.sync_api import sync_playwright

ROUTES = ['/start', '/en/start', '/matcher', '/en/matcher']
JS = ['/matcher-v2.js', '/lead-form-runtime.js']
ORIGIN = 'https://forms.invalid'
PROVIDER = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'
WIDGET = """window.turnstile = {
 render(el,o){window.opts=o; window.count=0; document.body.dataset.mounted='yes'; return 'test-id'},
 reset(id){if (id==='test-id') document.body.dataset.resets=++window.count}, remove(){}
}"""

def run(assets, policies, exe):
    problems = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=exe, args=['--disable-background-networking'])
        print('Chromium',browser.version,flush=True)
        for path in ROUTES:
            start = path.endswith('start')
            ctx = browser.new_context(offline=True, service_workers='block')
            page = ctx.new_page()
            page.set_default_timeout(4000)
            posts,attempts,errors = [],[],[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            def serve(route):
                r = route.request
                url = r.url
                if r.method=='GET' and url==ORIGIN+path:
                    return route.fulfill(body=assets[path],content_type='text/html; charset=utf-8',
                                         headers={'Content-Security-Policy':policies[path]})
                if r.method=='GET' and url in [ORIGIN+j for j in JS]:
                    return route.fulfill(body=assets[url[len(ORIGIN):]],content_type='text/javascript')
                if r.method=='GET' and url==PROVIDER:
                    attempts.append(1)
                    if not start and len(attempts)==1:
                        return route.abort()
                    return route.fulfill(body=WIDGET,content_type='text/javascript')
                if r.method=='POST' and url==ORIGIN+'/api/route':
                    return route.fulfill(status=503,json={})
                if r.method=='POST' and url==ORIGIN+'/api/lead':
                    posts.append(r.post_data_json)
                    return route.fulfill(status=200,json={'ok':len(posts)==2})
                return route.abort()
            ctx.route('**/*', serve)
            page.add_init_script("""window.addEventListener('error',e=>{
                if(e.target.tagName==='SCRIPT' && e.target.src==='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit')
                    document.body.dataset.providerError='yes';
            },true)""")
            page.goto(ORIGIN+path)
            if not start:
                for value in ['adult','research','intro']:
                    page.locator('[data-value="'+value+'"]').click()
                page.fill('#matcher-goal','Synthetic')
                page.click('#matcher-run')
                page.wait_for_selector('#matcher-lead-submit:disabled')
                page.wait_for_selector('body[data-provider-error]')
                page.click('#matcher-run')
            page.wait_for_selector('body[data-mounted]')
            assert len(attempts)==(1 if start else 2)
            assert page.evaluate("opts.action==='lead_submit' && opts['response-field']===false && !!opts.sitekey")
            form = page.locator('#application-form' if start else '#matcher-lead-form')
            btn = form.locator('button[type=submit]')
            form.locator('[name=name]' if start else '#matcher-lead-name').fill('Test')
            form.locator('[name=contact]' if start else '#matcher-lead-contact').fill('qa@example.invalid')
            form.locator('[name=privacyConsent]' if start else '#matcher-lead-consent').check()
            assert btn.is_disabled()
            for event in ['expired-callback','error-callback','timeout-callback']:
                page.evaluate("opts.callback('test-old')")
                assert btn.is_enabled()
                page.evaluate("e=>opts[e]()",event)
                assert btn.is_disabled()
                form.evaluate('f=>f.requestSubmit()')
            assert not posts
            for n in [1,2]:
                page.evaluate("n=>opts.callback('test-'+n)",n)
                assert btn.is_enabled()
                form.evaluate('f=>{f.requestSubmit();f.requestSubmit()}')
                page.wait_for_selector(f'body[data-resets="{n}"]')
                assert len(posts)==n and btn.is_disabled()
                assert posts[-1]['cf-turnstile-response']=='test-'+str(n)
                assert posts[-1]['sourcePath']==path
                assert posts[-1]['locale']==('en' if path.startswith('/en/') else 'ru')
                msg=form.locator('[data-lead-message]' if start else '#matcher-lead-message')
                if ('error' if n==1 else 'success') not in msg.get_attribute('class').split():
                    problems.append(path+' wrong UI for ok='+str(n==2))
            assert not errors,errors
            print(path,'mock_posts',len(posts),'loads',len(attempts),'issues',[s for s in problems if s.startswith(path+' ')],flush=True)
            ctx.close()
        browser.close()
    assert not problems,problems
    print('PASS 4/4 offline')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    import turnstile_r2_release as release
    release.verify()
    live=release.LIVE
    cfg=json.loads((live/'vercel.json').read_bytes())
    policies={r['source']:h['value'] for r in cfg['headers'] for h in r['headers'] if h['key'].lower()=='content-security-policy'}
    assets={p:(live/(p[1:]+('.html' if p in ROUTES else ''))).read_bytes() for p in ROUTES+JS}
    run(assets,policies,os.getenv('CHROME_BIN') or shutil.which('google-chrome') or shutil.which('chromium'))

"""Start a temporary real WSGI server, verify HTTP, capture UI, and always stop it.

Run after migrate / seed_demo / collectstatic. Does not reset or administer anything.
"""
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import time
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
with socket.socket() as sock:
    sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
base=f'http://127.0.0.1:{port}'
env={**os.environ,'DEBUG':'1','ALLOWED_HOSTS':'127.0.0.1,localhost','SECRET_KEY':secrets.token_urlsafe(64)}
process=subprocess.Popen([sys.executable,'-m','waitress',f'--listen=127.0.0.1:{port}','config.wsgi:application'],cwd=ROOT,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
try:
    for _ in range(30):
        try:
            with opener.open(base+'/health/',timeout=2) as response:
                if response.status==200: break
        except Exception: time.sleep(.2)
    checks=[]
    for path in ['/health/','/login/','/static/app.css','/static/app.js']:
        with opener.open(base+path,timeout=5) as response:
            body=response.read();checks.append({'path':path,'status':response.status,'bytes':len(body)})
    from playwright.sync_api import sync_playwright, expect
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,timeout=30000)
        page=browser.new_page(viewport={'width':1440,'height':1000})
        page.goto(base+'/login/');page.get_by_label('Username',exact=True).fill('nurse.demo');page.get_by_label('Password',exact=True).fill('CareFlow-Demo!2026');page.get_by_role('button',name='Sign in',exact=True).click()
        expect(page.get_by_role('heading',name='My patients',exact=True)).to_be_visible()
        screenshots=ROOT/'docs'/'screenshots';screenshots.mkdir(exist_ok=True)
        page.screenshot(path=str(screenshots/'patients-desktop.png'))
        page.locator('.patient-card').filter(has_text='Emily Carter').click();expect(page.get_by_role('heading',name='Patient overview',exact=True)).to_be_visible();page.screenshot(path=str(screenshots/'patient-summary.png'))
        page.get_by_role('navigation',name='Patient chart',exact=True).get_by_role('link',name='MAR',exact=True).click()
        row=page.locator('#mar-list .row').filter(has_text='Azithromycin');row.get_by_role('button',name='Verify & administer',exact=True).click()
        d=page.get_by_role('dialog');d.get_by_label('Patient wristband',exact=True).fill('PAT-SYN-10027');d.get_by_label('Medication barcode',exact=True).fill('MED-SYN-AZITHROMYCIN-500');d.get_by_role('button',name='Verify safety checks',exact=True).click()
        expect(d.get_by_role('heading',name='Confirm simulated administration',exact=True)).to_be_visible();page.screenshot(path=str(screenshots/'medication-verification.png'))
        d.get_by_role('button',name='Cancel',exact=True).click()
        page.set_viewport_size({'width':390,'height':844});page.goto(base+'/patients');expect(page.locator('.patient-card').first).to_be_visible();page.screenshot(path=str(screenshots/'patients-mobile.png'))
        browser.close()
    report={'server':'Waitress 3.0.2','checks':checks,'browser_login':'passed','captures':'desktop, mobile, summary, medication safety review','clinical_administration_performed':False}
    (ROOT/'docs'/'runtime-smoke.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report,indent=2))
finally:
    process.terminate()
    try: process.wait(timeout=5)
    except subprocess.TimeoutExpired: process.kill();process.wait()

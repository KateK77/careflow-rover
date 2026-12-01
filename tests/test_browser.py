"""Visible UI workflows against an isolated, migrated Django test database."""
import os
from pathlib import Path
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.test import override_settings
from playwright.sync_api import sync_playwright, expect
from clinical.seed import seed_demo, DEMO_PASSWORD
from clinical.models import Encounter, MedicationAdministration, Task, Handoff

@override_settings(PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'])
class BrowserBase(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.screens=Path(__file__).resolve().parents[1]/'docs'/'screenshots-v3'
        cls.screens.mkdir(parents=True,exist_ok=True)
    def setUp(self):
        seed_demo()
        self.prepare_browser_data()
        self.pw=sync_playwright().start()
        self.browser=self.pw.chromium.launch(headless=True,timeout=30000)
        self.context=self.browser.new_context(viewport={'width':1440,'height':1000})
        self.page=self.context.new_page();self.page.set_default_timeout(12000)
        self.errors=[];self.page.on('pageerror',lambda error:self.errors.append(str(error)))
    def prepare_browser_data(self):
        """Prepare isolated fixtures before Playwright starts its event loop."""
        pass
    def tearDown(self):
        if self._outcome.result and (self._outcome.result.failures or self._outcome.result.errors):
            target=Path('test-results');target.mkdir(exist_ok=True)
            self.page.screenshot(path=str(target/(self._testMethodName+'.png')),full_page=True)
        self.context.close();self.browser.close();self.pw.stop()
        self.assertEqual(self.errors,[],'Uncaught browser JavaScript errors')
        super().tearDown()
    def login(self,user='nurse.demo'):
        self.page.goto(self.live_server_url+'/login/')
        self.page.get_by_label('Username',exact=True).fill(user)
        self.page.get_by_label('Password',exact=True).fill(DEMO_PASSWORD)
        self.page.get_by_role('button',name='Sign in',exact=True).click()
        expect(self.page.get_by_role('heading',name='My patients' if user not in ['charge.demo','admin.demo'] else 'Unit patients',exact=True)).to_be_visible()
    def patient(self):
        self.page.locator('.patient-card').filter(has_text='Emily Carter').click()
        expect(self.page.get_by_role('heading',name='Patient overview',exact=True)).to_be_visible()
    def tab(self,label): self.page.get_by_role('navigation',name='Patient chart',exact=True).get_by_role('link',name=label,exact=True).click()
    def dialog(self): return self.page.get_by_role('dialog')
    def fill_vitals(self):
        for name,value in [('Heart rate · bpm','84'),('Systolic · mmHg','122'),('Diastolic · mmHg','76'),('Respiratory rate · /min','18'),('Temperature · °C','37.2'),('Oxygen saturation · %','97'),('Pain score · 0–10','2')]:
            self.dialog().get_by_label(name,exact=True).fill(value)

class BrowserWorkflows(BrowserBase):
    def test_login_search_navigation_logout(self):
        self.login();self.page.screenshot(path=str(self.screens/'patients-desktop.png'),full_page=True)
        self.page.get_by_label('Search patients',exact=True).fill('SYN-10027')
        expect(self.page.locator('.patient-card')).to_have_count(1);self.patient()
        self.page.screenshot(path=str(self.screens/'patient-summary.png'),full_page=True)
        self.page.get_by_role('button',name='Sign out',exact=True).click()
        expect(self.page.get_by_role('heading',name='Welcome to your shift.',exact=True)).to_be_visible()
    def test_medication_wrong_barcodes_then_administer_and_refresh(self):
        self.login();self.patient();self.tab('MAR')
        row=self.page.locator('#mar-list .row').filter(has_text='Azithromycin')
        row.get_by_role('button',name='Verify & administer',exact=True).click()
        d=self.dialog();d.get_by_label('Patient wristband',exact=True).fill('PAT-WRONG')
        d.get_by_label('Medication barcode',exact=True).fill('MED-SYN-AZITHROMYCIN-500')
        d.get_by_role('button',name='Verify safety checks',exact=True).click()
        expect(d.get_by_role('alert')).to_contain_text('Patient barcode does not match')
        d.get_by_label('Patient wristband',exact=True).fill('PAT-SYN-10027');d.get_by_label('Medication barcode',exact=True).fill('MED-WRONG')
        d.get_by_role('button',name='Verify safety checks',exact=True).click()
        expect(d.get_by_role('alert')).to_contain_text('Medication barcode mismatch')
        d.get_by_label('Medication barcode',exact=True).fill('MED-SYN-AZITHROMYCIN-500')
        d.get_by_role('button',name='Verify safety checks',exact=True).click()
        expect(d.get_by_role('heading',name='Confirm simulated administration',exact=True)).to_be_visible()
        self.page.screenshot(path=str(self.screens/'medication-verification.png'),full_page=True)
        d.get_by_role('checkbox').check();d.get_by_role('button',name='Confirm administration',exact=True).click();expect(d).not_to_be_visible()
        self.page.reload();self.page.get_by_label('Filter medication records',exact=True).select_option('all')
        expect(self.page.locator('#mar-list .row').filter(has_text='Azithromycin').first).to_contain_text('Administered')
        self.page.locator('#side-nav').get_by_role('link',name='Brain',exact=True).click()
        self.page.get_by_label('Filter tasks by status',exact=True).select_option('Completed')
        expect(self.page.locator('#task-list')).to_contain_text('Azithromycin')
    def test_vitals_io_and_assessment(self):
        self.login();self.patient();self.tab('Flowsheets');self.page.get_by_role('button',name='+ Record vitals',exact=True).click();self.fill_vitals()
        self.dialog().get_by_role('button',name='Save documentation',exact=True).click();expect(self.dialog()).not_to_be_visible()
        expect(self.page.locator('.vitals-strip')).to_contain_text('122/76')
        self.page.get_by_role('button',name='+ Document I/O',exact=True).click();self.dialog().get_by_label('Volume · mL',exact=True).fill('250');self.dialog().get_by_role('button',name='Save documentation',exact=True).click()
        expect(self.dialog()).not_to_be_visible();expect(self.page.locator('#main')).to_contain_text('550 mL')
        self.page.get_by_role('button',name='+ Assessment',exact=True).click();self.dialog().get_by_label('Findings / follow-up',exact=True).fill('Synthetic assessment complete.');self.dialog().get_by_role('button',name='Save documentation',exact=True).click()
        expect(self.dialog()).not_to_be_visible();expect(self.page.locator('#main')).to_contain_text('Synthetic assessment complete.')
    def test_specimen_mismatch_collection_and_label(self):
        self.login();self.patient();self.tab('Orders & labs')
        self.page.get_by_role('button',name='Collect specimen',exact=True).click()
        self.dialog().get_by_label('Patient wristband',exact=True).fill('PAT-SYN-10027');self.dialog().get_by_role('button',name='Start collection',exact=True).click()
        expect(self.dialog().get_by_role('heading',name='Confirm specimen collection',exact=True)).to_be_visible()
        d=self.dialog();d.get_by_label('Patient wristband',exact=True).fill('PAT-SYN-10027');d.get_by_label('Specimen label barcode',exact=True).fill('WRONG');d.get_by_label('Collection site',exact=True).fill('Left antecubital');d.get_by_role('checkbox').check();d.get_by_role('button',name='Confirm collection',exact=True).click()
        expect(d.get_by_role('alert')).to_contain_text('Specimen label mismatch')
        d.get_by_label('Specimen label barcode',exact=True).fill('SPC-SYN-10027-1');d.get_by_role('button',name='Confirm collection',exact=True).click();expect(d).not_to_be_visible()
        expect(self.page.locator('.row').filter(has_text='Complete blood count')).to_contain_text('Collected')
        self.page.locator('.row').filter(has_text='Complete blood count').get_by_role('button',name='Print label',exact=True).click();expect(self.page.locator('.print-label')).to_contain_text('SYNTHETIC / DEMO ONLY')
    def test_chat_send_persists(self):
        self.login();self.page.locator('#side-nav').get_by_role('link',name='Chat',exact=True).click()
        self.page.get_by_label('Message',exact=True).fill('UI test: please review synthetic observations.');self.page.get_by_role('button',name='Send',exact=True).click()
        expect(self.page.locator('#messages')).to_contain_text('UI test: please review synthetic observations.')
        self.page.reload();expect(self.page.locator('#messages')).to_contain_text('UI test: please review synthetic observations.')
    def test_handoff_submission_and_incoming_ack(self):
        self.login();self.patient();self.tab('Handoff');self.page.get_by_role('button',name='+ Prepare handoff',exact=True).click()
        d=self.dialog();d.get_by_label('Incoming nurse',exact=True).select_option(label='Jordan Nurse01');d.get_by_label('Assessment',exact=True).fill('Stable synthetic observations.');d.get_by_label('Recommendation / follow-up',exact=True).fill('Review pending laboratory collection.');d.get_by_role('button',name='Submit handoff',exact=True).click();expect(d).not_to_be_visible()
        self.page.get_by_role('button',name='Sign out',exact=True).click();self.login('nurse01.demo');self.page.goto(self.live_server_url+'/handoffs')
        self.page.get_by_role('button',name='Acknowledge receipt',exact=True).first.click();self.dialog().get_by_role('checkbox').check();self.dialog().get_by_role('button',name='Acknowledge receipt',exact=True).click();expect(self.dialog()).not_to_be_visible()
        expect(self.page.locator('#main')).to_contain_text('Acknowledged')
    def test_assistant_ui_restrictions(self):
        self.login('assistant.demo');self.patient();self.tab('MAR');expect(self.page.get_by_role('button',name='Verify & administer',exact=True)).to_have_count(0)
        self.tab('Flowsheets');expect(self.page.get_by_role('button',name='+ Record vitals',exact=True)).to_be_visible()
    def test_notes_sign_addendum_and_device(self):
        self.login();self.patient();self.tab('Notes');self.page.get_by_role('button',name='+ New note',exact=True).click()
        self.dialog().get_by_label('Note content',exact=True).fill('Synthetic nursing note from browser test.');self.dialog().get_by_role('button',name='Save draft',exact=True).click();expect(self.dialog()).not_to_be_visible()
        self.page.get_by_role('button',name='Sign note',exact=True).click();self.dialog().get_by_role('checkbox').check();self.dialog().get_by_role('button',name='Sign note',exact=True).click();expect(self.dialog()).not_to_be_visible()
        note=self.page.locator('.note-card').filter(has_text='Synthetic nursing note from browser test.');expect(note).to_contain_text('Signed');expect(note.get_by_role('button',name='Edit draft',exact=True)).to_have_count(0)
        self.tab('LDAs');self.page.get_by_role('button',name='Assess device',exact=True).click();self.dialog().get_by_label('Assessment / maintenance activity',exact=True).fill('Dressing changed in simulation.');self.dialog().get_by_role('button',name='Save assessment',exact=True).click();expect(self.dialog()).not_to_be_visible();expect(self.page.locator('#main')).to_contain_text('Dressing changed in simulation.')
    def test_responsive_layout_and_accessible_controls(self):
        self.login()
        for width in [375,390,430,768,1280]:
            with self.subTest(width=width):
                self.page.set_viewport_size({'width':width,'height':900});self.page.goto(self.live_server_url+'/patients')
                expect(self.page.locator('.patient-card').first).to_be_visible()
                self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),width)
                if width<768:
                    expect(self.page.locator('#bottom-nav')).to_be_visible();self.page.locator('#bottom-nav').get_by_role('link',name='Brain',exact=True).click();expect(self.page.get_by_role('heading',name='My Brain',exact=True)).to_be_visible()
                self.page.goto(self.live_server_url+'/patients');self.patient();self.tab('MAR')
                expect(self.page.locator('#mar-list .row').first).to_be_visible();self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),width)
        self.page.set_viewport_size({'width':390,'height':844});self.page.goto(self.live_server_url+'/patients');expect(self.page.locator('.patient-card').first).to_be_visible();self.page.screenshot(path=str(self.screens/'patients-mobile.png'),full_page=True)
        self.assertEqual(self.page.locator('input:not([type=hidden])').evaluate_all('(els)=>els.filter(e=>!e.labels.length&&!e.getAttribute("aria-label")).length'),0)
        self.assertEqual(self.page.locator('button').evaluate_all('(els)=>els.filter(e=>!e.textContent.trim()&&!e.getAttribute("aria-label")).length'),0)
    def test_demo_reset_through_admin_ui(self):
        self.login('admin.demo');self.page.goto(self.live_server_url+'/admin');self.page.get_by_role('button',name='Reset synthetic data',exact=True).click()
        self.dialog().get_by_label('Type RESET SYNTHETIC DATA',exact=True).fill('RESET SYNTHETIC DATA');self.dialog().get_by_role('button',name='Reset synthetic data',exact=True).click();expect(self.dialog()).not_to_be_visible();expect(self.page.get_by_role('heading',name='Demo administration',exact=True)).to_be_visible()

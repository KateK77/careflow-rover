"""V3 regression coverage; all mutations use isolated test databases."""
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.utils import timezone
from playwright.sync_api import expect
from clinical.models import (Conversation, Encounter, MedicationSchedule, Message,
                             Notification, TaskHistory, VitalObservation)
from clinical.seed import seed_demo
from .test_browser import BrowserBase


@override_settings(PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'])
class V3Integrity(TestCase):
    @classmethod
    def setUpTestData(cls):
        seed_demo()
        cls.nurse=User.objects.get(username='nurse.demo')
        cls.charge=User.objects.get(username='charge.demo')
        cls.e=Encounter.objects.get(patient__mrn='SYN-10027')

    def setUp(self): self.client.force_login(self.nurse)

    def test_unavailable_orders_keep_history_and_exclude_pending(self):
        s=MedicationSchedule.objects.get(order__encounter=self.e,order__medication__name='Azithromycin',status='Scheduled')
        order=s.order
        for status in ['Discontinued','Cancelled','Expired','Not started']:
            with self.subTest(status=status):
                order.status=status if status in ['Discontinued','Cancelled'] else 'Active'
                order.starts_at=timezone.now()-timedelta(days=1)
                order.ends_at=timezone.now()+timedelta(days=1)
                if status=='Expired': order.ends_at=timezone.now()-timedelta(hours=1)
                if status=='Not started': order.starts_at=timezone.now()+timedelta(hours=1)
                order.save()
                data=self.client.get(f'/api/patients/{self.e.pk}/').json()
                med=next(m for m in data['medications'] if m['id']==s.pk)
                task=next(t for t in data['tasks'] if t['schedule']==s.pk)
                self.assertEqual(med['status'],status);self.assertFalse(med['is_open'])
                self.assertEqual(task['status'],status);self.assertFalse(task['is_open'])
                self.assertEqual(data['patient']['task_count'],sum(t['is_open'] for t in data['tasks']))
                for action,fields in [('task',{'id':task['id'],'status':'In Progress'}),('med_status',{'id':s.pk,'status':'Held','reason':'test'})]:
                    response=self.client.post('/api/action/',json.dumps({'action':action,'encounter':self.e.pk,**fields}),content_type='application/json')
                    self.assertEqual(response.status_code,409,response.content)
                s.refresh_from_db();self.assertEqual(s.status,'Scheduled')
                self.assertEqual(med['stored_status'],'Scheduled')
        old=MedicationSchedule.objects.filter(order=order,status='Administered').first()
        self.assertIsNotNone(old)
        self.assertEqual(old.display_status,'Administered')
        self.assertFalse(old.is_open)

    def test_notification_title_and_destination_require_membership(self):
        c=Conversation.objects.create(title='V3 care coordination',encounter=self.e)
        c.participants.add(self.nurse,self.charge)
        m=Message.objects.create(conversation=c,sender=self.charge,content='Private message body')
        n=Notification.objects.create(recipient=self.nurse,encounter=self.e,kind='Message',title='New secure message',route='/chat',event_key=f'message-{m.pk}-{self.nurse.pk}')
        for route in ['/chat',f'/chat/{c.pk}']:
            n.route=route;n.save()
            row=next(x for x in self.client.get('/api/bootstrap/').json()['notifications'] if x['id']==n.pk)
            self.assertEqual(row['conversation_title'],c.title)
            self.assertEqual(row['route'],f'/chat/{c.pk}')
            self.assertNotIn(m.content,str(row))
        c.participants.remove(self.nurse)
        row=next(x for x in self.client.get('/api/bootstrap/').json()['notifications'] if x['id']==n.pk)
        self.assertIsNone(row['conversation_title']);self.assertEqual(row['route'],'/chat/unavailable')
        c.participants.add(self.nurse);m.delete()
        row=next(x for x in self.client.get('/api/bootstrap/').json()['notifications'] if x['id']==n.pk)
        self.assertIsNone(row['conversation_title'])

    def test_notification_title_respects_chart_access_even_for_member(self):
        c=Conversation.objects.create(title='Restricted patient',encounter=self.e)
        c.participants.add(self.nurse,self.charge)
        Notification.objects.create(recipient=self.nurse,kind='Message',title='New secure message',route=f'/chat/{c.pk}',event_key='legacy-without-source')
        self.e.care_team.remove(self.nurse);self.e.nurse=self.charge;self.e.save()
        row=next(x for x in self.client.get('/api/bootstrap/').json()['notifications'] if x['event_key']=='legacy-without-source')
        self.assertIsNone(row['conversation_title']);self.assertEqual(row['route'],'/chat/unavailable')

    def test_history_resolves_inactive_actor_and_preserves_reason(self):
        task=self.e.tasks.filter(category='Care').first()
        TaskHistory.objects.create(task=task,actor=self.charge,status='Deferred',reason='Patient requested a later visit')
        self.charge.is_active=False;self.charge.save()
        data=self.client.get('/api/bootstrap/').json()
        event=next(t for t in data['tasks'] if t['id']==task.pk)['history'][0]
        self.assertEqual(event['actor']['name'],'Morgan Taylor')
        self.assertEqual(event['actor']['role'],'charge')
        self.assertEqual(event['reason'],'Patient requested a later visit')
        self.assertNotIn(self.charge.pk,[u['id'] for u in data['staff']])


class V3Browser(BrowserBase):
    def prepare_browser_data(self):
        self.nurse=User.objects.get(username='nurse.demo')
        self.charge=User.objects.get(username='charge.demo')
        self.e=Encounter.objects.get(patient__mrn='SYN-10027')
        Notification.objects.filter(recipient=self.nurse).update(read_at=timezone.now())
        if 'empty_state' in self._testMethodName:
            for c in Conversation.objects.filter(participants=self.nurse): c.participants.remove(self.nurse)
        if 'multiday' in self._testMethodName:
            self.c=Conversation.objects.create(title='V3 dated conversation')
            self.c.participants.add(self.nurse,self.charge)
            self.first=Message.objects.create(conversation=self.c,sender=self.charge,content='Earlier shift',at=timezone.now()-timedelta(days=2))
            self.second=Message.objects.create(conversation=self.c,sender=self.nurse,content='Later shift',at=timezone.now())
            Notification.objects.create(recipient=self.nurse,title='New secure message',kind='Message',route='/chat',event_key=f'message-{self.first.pk}-{self.nurse.pk}')
        if 'observation_details' in self._testMethodName:
            self.old=self.e.vitals.order_by('measured_at').first()
            self.old.measured_at-=timedelta(days=1);self.old.save()
            self.correction=VitalObservation.objects.create(encounter=self.e,actor=self.old.actor,measured_at=self.old.measured_at,values={**self.old.values,'heart_rate':80},correction_of=self.old,correction_reason='V3 historical correction')
        if 'task_history' in self._testMethodName:
            self.task=self.e.tasks.filter(category='Care').first()
            TaskHistory.objects.create(task=self.task,actor=self.charge,status='Deferred',reason='Follow up after rest')

    def db_call(self, callback):
        # Playwright's sync facade runs an event loop in this thread; keep ORM
        # fixture mutations in another thread without disabling Django safeguards.
        with ThreadPoolExecutor(max_workers=1) as executor:
            return executor.submit(callback).result()

    def test_badge_zero_positive_and_clear_after_refresh(self):
        self.login()
        expect(self.page.locator('#notification-count')).not_to_be_visible()
        expect(self.page.get_by_role('link',name='Notifications',exact=True)).to_be_visible()
        self.db_call(lambda: Notification.objects.create(recipient=self.nurse,title='V3 test update',kind='Observation',route='/patients',event_key='v3-unread'))
        self.page.reload()
        expect(self.page.locator('#notification-count')).to_have_text('1')
        expect(self.page.get_by_role('link',name='Notifications, 1 unread',exact=True)).to_be_visible()
        self.page.goto(self.live_server_url+'/notifications')
        self.page.get_by_role('button',name='Mark all as read',exact=True).click()
        expect(self.page.locator('#notification-count')).not_to_be_visible()
        expect(self.page.locator('.notification-row').filter(has_text='V3 test update')).to_contain_text('Read')
        self.page.reload()
        # hidden is also the initial shell state: await bootstrap/render before
        # asserting persistence or tearing down the shared live-server database.
        expect(self.page.locator('.notification-row').filter(has_text='V3 test update')).to_contain_text('Read')
        expect(self.page.locator('#notification-count')).not_to_be_visible()

    def test_notification_context_and_multiday_chat_draft(self):
        c,first,second=self.c,self.first,self.second
        self.login();self.page.goto(self.live_server_url+'/notifications')
        row=self.page.locator('.notification-row').filter(has_text=c.title)
        expect(row).to_be_visible();row.get_by_role('link',name='Open',exact=True).click()
        expect(self.page).to_have_url(self.live_server_url+f'/chat/{c.pk}')
        expect(self.page.locator('.message-date')).to_have_count(2)
        expect(self.page.locator('.message-date').first).to_contain_text(str(first.at.year))
        expect(self.page.locator('.bubble time').last).to_contain_text(str(second.at.year))
        self.page.get_by_label('Message',exact=True).fill('Keep this unsent draft')
        self.page.evaluate('refreshChat()')
        expect(self.page.get_by_label('Message',exact=True)).to_have_value('Keep this unsent draft')
        self.page.screenshot(path=str(self.screens/'v3-chat-desktop.png'),full_page=True)
        self.page.set_viewport_size({'width':390,'height':844})
        expect(self.page.get_by_label('Message',exact=True)).to_be_visible()
        self.page.screenshot(path=str(self.screens/'v3-chat-mobile.png'),full_page=True)

    def test_chat_empty_state_and_search_recovery(self):
        self.login();self.page.set_viewport_size({'width':390,'height':844})
        self.page.goto(self.live_server_url+'/chat')
        panel=self.page.locator('#conversation-list')
        expect(panel).to_contain_text('No conversations yet')
        panel.get_by_role('button',name='+ New conversation',exact=True).click()
        expect(self.dialog()).to_be_visible()
        self.dialog().get_by_role('button',name='Cancel',exact=True).click()
        def create_conversation():
            c=Conversation.objects.create(title='Searchable care team');c.participants.add(self.nurse)
        self.db_call(create_conversation)
        self.page.reload()
        self.page.get_by_label('Search conversations',exact=True).fill('unmatched query')
        expect(panel).to_contain_text('No matching conversations')
        panel.get_by_role('button',name='Clear search',exact=True).click()
        expect(panel).to_contain_text('Searchable care team')

    def test_observation_details_effective_dates_and_mobile_width(self):
        old,correction=self.old,self.correction
        self.login();self.patient();self.tab('Flowsheets')
        row=self.page.locator(f'#observation-{correction.pk}')
        expect(row.locator('td').first).not_to_contain_text('Documented')
        row.locator('summary').click()
        expect(row).to_contain_text('V3 historical correction')
        expect(row).to_contain_text('Sarah Miller')
        row.get_by_role('link',name=f'Correction of #{old.pk}',exact=True).click()
        expect(self.page.locator(f'#observation-{old.pk}')).to_contain_text('Corrected')
        expect(self.page.locator('.trend-point')).to_have_count(5)
        labels=self.page.locator('.trend-point').evaluate_all('(nodes)=>nodes.map(n=>n.getAttribute("aria-label"))')
        self.assertTrue(all('bpm,' in x and str(old.measured_at.year) in x for x in labels))
        expect(self.page.locator('.vitals-strip .vital').first).to_contain_text('92')
        self.page.screenshot(path=str(self.screens/'v3-observations-desktop.png'),full_page=True)
        for width in [375,390,768]:
            self.page.set_viewport_size({'width':width,'height':844})
            self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),width)
        self.page.set_viewport_size({'width':390,'height':844})
        self.page.screenshot(path=str(self.screens/'v3-observations-mobile.png'),full_page=True)

    def test_medication_inactive_history_and_role_controls(self):
        self.login();self.patient();self.tab('MAR')
        expect(self.page.locator('#mar-list')).not_to_contain_text('Albuterol')
        self.page.get_by_label('Filter medication records',exact=True).select_option('all')
        row=self.page.locator('#mar-list .row').filter(has_text='Albuterol').filter(has_text='Stored occurrence: Scheduled')
        expect(row.locator('.badge')).to_have_text('Discontinued')
        expect(row.get_by_role('button')).to_have_count(0)
        self.page.screenshot(path=str(self.screens/'v3-mar-history.png'),full_page=True)
        self.page.goto(self.live_server_url+'/brain')
        self.page.get_by_label('Filter tasks by patient',exact=True).fill('Emily')
        expect(self.page.locator('#task-list')).not_to_contain_text('Albuterol')
        self.page.get_by_label('Filter tasks by status',exact=True).select_option('Cancelled')
        expect(self.page.locator('#task-list')).to_contain_text('Albuterol')
        expect(self.page.get_by_role('button',name='Manage task',exact=True)).to_have_count(0)
        self.page.get_by_role('button',name='Sign out',exact=True).click()
        self.login('assistant.demo');self.patient();self.tab('MAR')
        expect(self.page.get_by_role('button',name='Verify & administer',exact=True)).to_have_count(0)

    def test_task_history_actor_context_and_reason(self):
        task=self.task
        self.login();self.page.goto(self.live_server_url+'/brain')
        self.page.get_by_label('Filter tasks by patient',exact=True).fill('Emily')
        self.page.get_by_label('Filter tasks by category',exact=True).select_option('Care')
        self.page.get_by_role('button',name='History',exact=True).click()
        expect(self.dialog()).to_contain_text('Morgan Taylor · Charge Nurse')
        expect(self.dialog()).to_contain_text('Follow up after rest')
        expect(self.dialog()).to_contain_text(f'Care workflow · {task.title}')
        self.page.screenshot(path=str(self.screens/'v3-task-history.png'),full_page=True)

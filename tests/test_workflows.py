import io
import json
from datetime import timedelta
from PIL import Image
from django.conf import settings
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, Client, override_settings
from django.utils import timezone
from clinical.models import *
from clinical.seed import seed_demo, DEMO_PASSWORD
from clinical.services import visible_encounters

@override_settings(PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'])
class ClinicalWorkflows(TestCase):
    @classmethod
    def setUpTestData(cls):
        seed_demo()
        cls.nurse=User.objects.get(username='nurse.demo')
        cls.charge=User.objects.get(username='charge.demo')
        cls.assistant=User.objects.get(username='assistant.demo')
        cls.admin=User.objects.get(username='admin.demo')
        cls.doctor=User.objects.get(username='physician.demo')
        cls.e=Encounter.objects.get(patient__mrn='SYN-10027')
        cls.s=MedicationSchedule.objects.get(order__encounter=cls.e,order__medication__name='Azithromycin',status='Scheduled')
    def setUp(self): self.client.force_login(self.nurse)
    def post(self,action,**values):
        return self.client.post('/api/action/',json.dumps({'action':action,'encounter':self.e.pk,'request_id':str(uuid.uuid4()),**values}),content_type='application/json')
    def med_data(self,s=None):
        s=s or self.s
        return {'id':s.pk,'encounter':s.order.encounter_id,'patient_barcode':s.order.encounter.patient.barcode,'medication_barcode':s.order.medication.barcode,'dose':str(s.order.dose),'route':s.order.route,'assessment':'Synthetic assessment complete.'}
    def verify(self,s=None,**changes): return self.post('verify_med',**{**self.med_data(s),**changes})
    def administer(self,s=None,**changes):
        response=self.verify(s)
        self.assertEqual(response.status_code,200,response.content)
        return self.post('administer',**{**self.med_data(s),'verification':response.json()['verification'],'confirm':True,**changes})
    def vital_data(self): return {'heart_rate':82,'systolic':118,'diastolic':74,'respiratory_rate':17,'temperature':37,'spo2':97,'pain':2}
    def lab(self): return self.e.labs.get(status='Awaiting Collection')

    def test_seed_counts_and_idempotency(self):
        self.assertEqual(Patient.objects.count(),40);self.assertEqual(MedicationOrder.objects.count(),200)
        self.assertEqual(MedicationAdministration.objects.count(),300);self.assertEqual(VitalObservation.objects.count(),200)
        self.assertEqual(LaboratoryOrder.objects.count(),80);self.assertEqual(SpecimenCollection.objects.count(),40)
        self.assertEqual(Message.objects.count(),50);self.assertEqual(Handoff.objects.count(),20)
        seed_demo();self.assertEqual(Patient.objects.count(),40)
    def test_password_login_and_logout(self):
        self.client.logout();r=self.client.post('/login/',{'username':'nurse.demo','password':DEMO_PASSWORD})
        self.assertEqual(r.status_code,302);self.assertEqual(self.client.get('/api/bootstrap/').status_code,200)
        self.client.post('/logout/');self.assertEqual(self.client.get('/api/bootstrap/').status_code,401)
    def test_invalid_password_and_inactive_account(self):
        self.client.logout();r=self.client.post('/login/',{'username':'nurse.demo','password':'incorrect'})
        self.assertContains(r,'Invalid username or password')
        self.nurse.is_active=False;self.nurse.save();self.assertFalse(self.client.login(username='nurse.demo',password=DEMO_PASSWORD))
    def test_login_throttle(self):
        self.client.logout()
        for _ in range(11): r=self.client.post('/login/',{'username':'nurse.demo','password':'bad'})
        self.assertContains(r,'Too many attempts')
    def test_csrf_protects_mutations(self):
        c=Client(enforce_csrf_checks=True);c.force_login(self.nurse)
        self.assertEqual(c.post('/api/action/',json.dumps({'action':'vitals'}),content_type='application/json').status_code,403)
    def test_nurse_only_assigned_patients(self):
        r=self.client.get('/api/bootstrap/');self.assertEqual(len(r.json()['patients']),8)
        other=Encounter.objects.exclude(nurse=self.nurse).first()
        self.assertEqual(self.client.get(f'/api/patients/{other.pk}/').status_code,403)
    def test_charge_only_own_unit(self):
        self.client.force_login(self.charge);other=Encounter.objects.exclude(unit=self.charge.profile.unit).first()
        self.assertEqual(self.client.get(f'/api/patients/{other.pk}/').status_code,403)
    def test_assistant_cannot_verify_med(self):
        self.client.force_login(self.assistant);self.assertEqual(self.verify().status_code,403)
    def test_assistant_cannot_directly_administer(self):
        self.client.force_login(self.assistant);self.assertEqual(self.post('administer',**self.med_data(),confirm=True).status_code,403)
    def test_admin_has_no_clinical_medication_permission(self):
        self.client.force_login(self.admin);self.assertEqual(self.verify().status_code,403)
    def test_wrong_patient_blocked_and_audited(self):
        r=self.verify(patient_barcode='PAT-SYN-10028');self.assertEqual(r.status_code,422)
        self.assertIn('Patient barcode',r.json()['error']);self.assertTrue(AuditEvent.objects.filter(outcome='Validation failure').exists())
    def test_wrong_medication_blocked(self): self.assertEqual(self.verify(medication_barcode='MED-SYN-WRONG').status_code,422)
    def test_wrong_dose_blocked(self): self.assertEqual(self.verify(dose='100').status_code,422)
    def test_wrong_route_blocked(self): self.assertEqual(self.verify(route='IM').status_code,422)
    def test_nan_dose_rejected(self): self.assertEqual(self.verify(dose='NaN').status_code,422)
    def test_discontinued_order_blocked(self):
        s=MedicationSchedule.objects.get(order__encounter=self.e,order__status='Discontinued',status='Scheduled')
        self.assertEqual(self.verify(s).status_code,409)
    def test_cancelled_order_blocked(self):
        self.s.order.status='Cancelled';self.s.order.save();self.assertEqual(self.verify().status_code,409)
    def test_expired_order_blocked(self):
        self.s.order.ends_at=timezone.now()-timedelta(minutes=1);self.s.order.save();self.assertEqual(self.verify().status_code,409)
    def test_future_occurrence_blocked(self):
        self.s.due_at=timezone.now()+timedelta(hours=5);self.s.save();self.assertEqual(self.verify().status_code,409)
    def test_allergy_conflict_blocked(self):
        s=MedicationSchedule.objects.get(order__encounter=self.e,order__medication__name='Amoxicillin',status='Scheduled')
        self.assertEqual(self.verify(s).status_code,409)
    def test_required_assessment(self):
        s=MedicationSchedule.objects.get(order__encounter__patient__mrn='SYN-10028',order__medication__name='Insulin lispro',status='Scheduled')
        self.assertEqual(self.verify(s,assessment='').status_code,422)
    def test_administer_updates_mar_brain_and_timeline(self):
        self.assertEqual(self.administer().status_code,200)
        self.s.refresh_from_db();self.assertEqual(self.s.status,'Administered')
        self.assertEqual(Task.objects.get(schedule=self.s).status,'Completed')
        self.assertTrue(AuditEvent.objects.filter(action='administer',encounter_id_snapshot=self.e.pk).exists())
        self.client.logout();self.client.force_login(self.nurse)
        r=self.client.get(f'/api/patients/{self.e.pk}/');self.assertTrue(any(m['id']==self.s.pk and m['status']=='Administered' for m in r.json()['medications']))
    def test_direct_administer_without_verification_rejected(self): self.assertEqual(self.post('administer',**self.med_data(),confirm=True).status_code,422)
    def test_confirmation_required(self): self.assertEqual(self.administer(confirm=False).status_code,422)
    def test_duplicate_administration_rejected(self):
        r=self.verify();data={**self.med_data(),'verification':r.json()['verification'],'confirm':True}
        self.assertEqual(self.post('administer',**data).status_code,200)
        self.assertEqual(self.post('administer',**data).status_code,409)
        self.assertEqual(MedicationAdministration.objects.filter(schedule=self.s).count(),1)
    def test_expired_verification(self):
        r=self.verify();Verification.objects.filter(pk=r.json()['verification']).update(expires_at=timezone.now()-timedelta(seconds=1))
        self.assertEqual(self.post('administer',**self.med_data(),verification=r.json()['verification'],confirm=True).status_code,409)
    def test_other_users_verification_not_usable(self):
        r=self.verify();self.client.force_login(self.charge)
        self.assertEqual(self.post('administer',**self.med_data(),verification=r.json()['verification'],confirm=True).status_code,422)
    def test_order_revalidated_after_scanning(self):
        r=self.verify();self.s.order.status='Discontinued';self.s.order.save()
        self.assertEqual(self.post('administer',**self.med_data(),verification=r.json()['verification'],confirm=True).status_code,409)
    def test_prn_creates_one_reassessment(self):
        s=MedicationSchedule.objects.get(order__encounter=self.e,order__prn=True,status='Scheduled')
        self.assertEqual(self.administer(s).status_code,200)
        self.assertEqual(Task.objects.filter(source_key__startswith='prn-',encounter=self.e).count(),1)
    def test_hold_requires_reason_and_completes_task(self):
        self.assertEqual(self.post('med_status',id=self.s.pk,status='Held',reason='').status_code,422)
        self.assertEqual(self.post('med_status',id=self.s.pk,status='Held',reason='Synthetic patient request').status_code,200)
        self.assertEqual(Task.objects.get(schedule=self.s).status,'Completed')
    def test_vitals_update_summary_task_notification(self):
        data=self.vital_data();data['spo2']=88
        r=self.post('vitals',**data);self.assertEqual(r.status_code,200);self.assertTrue(r.json()['warning'])
        self.assertEqual(self.e.vitals.order_by('-measured_at').first().values['spo2'],88)
        self.assertEqual(self.e.tasks.get(category='Vitals').status,'Completed')
        self.assertTrue(Notification.objects.filter(kind='Observation').exists())
    def test_assistant_can_document_vitals(self):
        self.client.force_login(self.assistant);self.assertEqual(self.post('vitals',**self.vital_data()).status_code,200)
    def test_vital_invalid_values_no_partial_writes(self):
        before=self.e.vitals.count();data=self.vital_data();data['spo2']=200
        self.assertEqual(self.post('vitals',**data).status_code,422);self.assertEqual(self.e.vitals.count(),before)
    def test_vital_missing_fields(self): self.assertEqual(self.post('vitals',heart_rate=88).status_code,422)
    def test_vital_correction_preserves_original(self):
        original=self.e.vitals.first();old=original.values.copy()
        self.assertEqual(self.post('vitals',**self.vital_data(),correction_of=original.pk,correction_reason='Transcription correction').status_code,200)
        original.refresh_from_db();self.assertEqual(original.values,old);self.assertEqual(original.correction.correction_reason,'Transcription correction')
    def test_io_and_invalid_category(self):
        self.assertEqual(self.post('io',direction='Intake',kind='Urine',volume_ml=200).status_code,422)
        self.assertEqual(self.post('io',direction='Intake',kind='Oral fluids',volume_ml=200).status_code,200)
    def test_assessment_and_pain_followup(self):
        self.assertEqual(self.post('assessment',category='Pain',finding='Requires follow-up',detail='Synthetic discomfort',pain=4,location='Abdomen',quality='Aching',intervention='Repositioning').status_code,200)
        self.assertTrue(self.e.tasks.filter(title='Pain reassessment').exists())
    def test_linked_tasks_cannot_bypass_medication_validation(self):
        t=Task.objects.get(schedule=self.s);self.assertEqual(self.post('task',id=t.pk,status='Completed',reason='Skip scan').status_code,422)
    def test_task_defer_requires_reason_and_has_history(self):
        t=self.e.tasks.get(category='Care')
        self.assertEqual(self.post('task',id=t.pk,status='Deferred').status_code,422)
        self.assertEqual(self.post('task',id=t.pk,status='Deferred',reason='Patient unavailable').status_code,200)
        self.assertTrue(t.history.filter(status='Deferred').exists())
    def test_task_completion_final(self):
        t=self.e.tasks.get(category='Care');self.assertEqual(self.post('task',id=t.pk,status='Completed',reason='Safety rounds done').status_code,200)
        self.assertEqual(self.post('task',id=t.pk,status='In Progress').status_code,409)
    def test_specimen_requires_start_and_correct_wristband(self):
        l=self.lab();self.assertEqual(self.post('lab_collect',id=l.pk,patient_barcode=self.e.patient.barcode,label_barcode=l.label,site='Left arm').status_code,409)
        self.assertEqual(self.post('lab_start',id=l.pk,patient_barcode='PAT-WRONG').status_code,422)
    def test_specimen_label_mismatch_and_duplicate(self):
        l=self.lab();self.post('lab_start',id=l.pk,patient_barcode=self.e.patient.barcode)
        self.assertEqual(self.post('lab_collect',id=l.pk,patient_barcode=self.e.patient.barcode,label_barcode='WRONG',site='Left arm').status_code,422)
        data={'id':l.pk,'patient_barcode':self.e.patient.barcode,'label_barcode':l.label,'site':'Left arm'}
        self.assertEqual(self.post('lab_collect',**data).status_code,200)
        self.assertEqual(self.post('lab_collect',**data).status_code,409)
        l.task.refresh_from_db();self.assertEqual(l.task.status,'Completed');self.assertEqual(SpecimenCollection.objects.filter(order=l).count(),1)
    def test_specimen_logistics_transition_rules(self):
        l=self.lab();self.client.force_login(self.charge)
        self.assertEqual(self.post('lab_transition',id=l.pk,status='Resulted',result='Normal').status_code,409)
    def test_phlebotomist_can_collect_but_not_medicate(self):
        self.client.force_login(User.objects.get(username='phlebotomist.demo'));self.assertEqual(self.verify().status_code,403)
        self.assertEqual(self.post('lab_start',id=self.lab().pk,patient_barcode=self.e.patient.barcode).status_code,200)
    def test_note_sign_preserves_history_and_addendum(self):
        self.post('note',content='First draft');n=self.e.notes.order_by('-pk').first()
        self.post('note_edit',id=n.pk,content='Reviewed draft');self.post('note_sign',id=n.pk)
        self.assertEqual(self.post('note_edit',id=n.pk,content='Overwrite').status_code,409)
        self.assertEqual(self.post('note',content='Additional context',addendum_to=n.pk).status_code,200)
        n.refresh_from_db();self.assertEqual(n.content,'Reviewed draft');self.assertTrue(n.revisions.filter(content='First draft').exists());self.assertEqual(n.addenda.count(),1)
    def test_other_author_cannot_sign(self):
        self.post('note',content='Draft');n=self.e.notes.order_by('-pk').first();self.client.force_login(self.charge)
        self.assertEqual(self.post('note_sign',id=n.pk).status_code,403)
    def test_assignment_changes_downstream_visibility(self):
        recipient=User.objects.get(username='nurse01.demo');self.client.force_login(self.charge)
        self.assertEqual(self.post('assignment',nurse=recipient.pk).status_code,200)
        self.assertFalse(visible_encounters(self.nurse).filter(pk=self.e.pk).exists());self.assertTrue(visible_encounters(recipient).filter(pk=self.e.pk).exists())
        self.client.force_login(self.nurse);self.assertEqual(self.verify().status_code,403)
    def test_assignment_cannot_cross_unit(self):
        self.client.force_login(self.charge);self.assertEqual(self.post('assignment',nurse=User.objects.get(username='nurse02.demo').pk).status_code,422)
    def test_handoff_recipient_ack_without_chart_access(self):
        recipient=User.objects.get(username='nurse01.demo')
        self.assertEqual(self.post('handoff',recipient=recipient.pk,situation='Stable',background='Pneumonia',assessment='Monitoring',recommendation='Review vitals').status_code,200)
        h=self.e.handoffs.order_by('-pk').first();self.client.force_login(recipient)
        self.assertEqual(self.client.get(f'/api/patients/{self.e.pk}/').status_code,403)
        self.assertEqual(self.post('handoff_ack',id=h.pk).status_code,200);h.refresh_from_db();self.assertIsNotNone(h.acknowledged_at)
    def test_handoff_wrong_user_cannot_acknowledge(self):
        h=self.e.handoffs.first();self.assertEqual(self.post('handoff_ack',id=h.pk).status_code,422)
    def test_chat_persists_and_read_status(self):
        c=Conversation.objects.filter(participants=self.nurse,encounter=self.e).first()
        r=self.client.post('/api/chat/write/',json.dumps({'id':c.pk,'content':'Please review synthetic observations.'}),content_type='application/json');self.assertEqual(r.status_code,200)
        self.client.force_login(self.doctor);self.client.post('/api/chat/write/',json.dumps({'id':c.pk,'action':'read'}),content_type='application/json')
        self.assertTrue(c.messages.order_by('-pk').first().read_by.filter(pk=self.doctor.pk).exists())
    def test_nonparticipant_chat_access_rejected(self):
        c=Conversation.objects.filter(encounter=self.e).first();self.client.force_login(self.assistant)
        r=self.client.post('/api/chat/write/',json.dumps({'id':c.pk,'content':'Unauthorized'}),content_type='application/json');self.assertEqual(r.status_code,422)
    def test_reassigned_nurse_loses_patient_chat(self):
        c=Conversation.objects.filter(encounter=self.e).first();self.client.force_login(self.charge);self.post('assignment',nurse=User.objects.get(username='nurse01.demo').pk);self.client.force_login(self.nurse)
        self.assertNotIn(c.pk,[x['id'] for x in self.client.get('/api/chat/').json()['conversations']])
    def test_notification_read_is_recipient_scoped(self):
        n=Notification.objects.filter(recipient=self.nurse).first();self.client.force_login(self.assistant);self.post('notification_read',id=n.pk);n.refresh_from_db();self.assertIsNone(n.read_at)
    def test_physician_order_creates_task(self):
        self.client.force_login(self.doctor)
        self.assertEqual(self.post('order_med',medication=Medication.objects.get(name='Hydrocortisone cream').pk,dose=1,frequency='Daily').status_code,200)
        self.assertTrue(self.e.tasks.filter(title='Hydrocortisone cream').exists())
    def test_physician_discontinue_cancels_future_tasks(self):
        self.client.force_login(self.doctor);self.assertEqual(self.post('order_cancel',id=self.s.order_id,reason='Simulation plan changed').status_code,200)
        self.s.refresh_from_db();self.assertEqual(self.s.status,'Cancelled');self.assertEqual(Task.objects.get(schedule=self.s).status,'Cancelled')
    def test_nurse_cannot_prescribe(self): self.assertEqual(self.post('order_med').status_code,403)
    def test_lda_removal_audited(self):
        l=self.e.ldas.first();self.assertEqual(self.post('lda_remove',id=l.pk,assessment='Removed intact',confirm_removal=True).status_code,200)
        l.refresh_from_db();self.assertEqual(l.status,'Removed');self.assertIsNotNone(l.removed_at)
    def test_blood_requires_different_authenticated_verifier(self):
        b=self.e.blood_orders.first();d={'id':b.pk,'patient_barcode':self.e.patient.barcode,'product_barcode':b.barcode}
        self.assertEqual(self.post('blood_verify',**d).status_code,200);self.assertEqual(self.post('blood_second',**d).status_code,403)
        self.assertEqual(self.post('blood_start',id=b.pk).status_code,409)
        self.client.force_login(self.charge);self.assertEqual(self.post('blood_second',**d).status_code,200)
        self.assertEqual(self.post('blood_start',id=b.pk).status_code,200)
        self.assertEqual(self.post('blood_complete',id=b.pk).status_code,422)
        self.post('vitals',**self.vital_data());self.assertEqual(self.post('blood_complete',id=b.pk).status_code,200)
    def test_blood_incompatible_flag_blocks(self):
        e=Encounter.objects.get(patient__mrn='SYN-10028');b=e.blood_orders.first()
        self.assertEqual(self.post('blood_verify',encounter=e.pk,id=b.pk,patient_barcode=e.patient.barcode,product_barcode=b.barcode).status_code,409)
    def test_operational_state_machine(self):
        self.post('operation',kind='Transport',destination='Imaging');o=self.e.operations.first()
        self.assertEqual(self.post('operation_update',id=o.pk,status='Completed').status_code,409)
        for status in ['Assigned','In Progress','Completed']: self.assertEqual(self.post('operation_update',id=o.pk,status=status).status_code,200)
        o.refresh_from_db();self.assertIsNotNone(o.completed_at)
    def test_audit_append_only(self):
        e=AuditEvent.objects.first()
        with self.assertRaises(ValidationError): e.save()
        with self.assertRaises(ValidationError): AuditEvent.objects.filter(pk=e.pk).update(outcome='Changed')
        with self.assertRaises(ValidationError): e.delete()
    def test_audit_requires_admin(self):
        self.assertEqual(self.client.get('/api/audit/').status_code,403);self.client.force_login(self.admin);self.assertEqual(self.client.get('/api/audit/?q=admission').status_code,200)
    def test_unauthorized_reset(self): self.assertEqual(self.post('demo_reset',confirmation='RESET SYNTHETIC DATA').status_code,403)
    def test_reset_confirmation_required(self):
        self.client.force_login(self.admin);self.assertEqual(self.post('demo_reset',confirmation='reset').status_code,422)
    def test_reset_retains_non_demo_records_and_audit(self):
        extra=Patient.objects.create(mrn='PORTFOLIO-KEEP',name='Unrelated synthetic fixture',dob='1980-01-01',sex='Female',is_demo=False)
        general=Conversation.objects.create(title='[Demo] User-owned conversation',is_demo=False)
        old_audit=AuditEvent.objects.first().pk;self.client.force_login(self.admin)
        self.assertEqual(self.post('demo_reset',confirmation='RESET SYNTHETIC DATA').status_code,200)
        self.assertTrue(Patient.objects.filter(pk=extra.pk).exists());self.assertTrue(AuditEvent.objects.filter(pk=old_audit).exists());self.assertEqual(Patient.objects.filter(is_demo=True).count(),40)
        self.assertTrue(Conversation.objects.filter(pk=general.pk).exists())
    @override_settings(DEMO_MODE=False)
    def test_reset_disabled_outside_demo(self):
        self.client.force_login(self.admin);self.assertEqual(self.post('demo_reset',confirmation='RESET SYNTHETIC DATA').status_code,422)
    def test_image_rejects_non_image(self):
        f=SimpleUploadedFile('bad.jpg',b'not an image',content_type='image/jpeg')
        self.assertEqual(self.client.post(f'/api/patients/{self.e.pk}/images/',{'image':f,'synthetic':'true','description':'Fake'}).status_code,422)
    def test_invalid_json_has_safe_error(self):
        r=self.client.post('/api/action/','not json',content_type='application/json');self.assertEqual(r.status_code,422);self.assertNotIn('Traceback',r.content.decode())
    def test_health_and_deep_link_shell(self):
        self.assertEqual(self.client.get('/health/').json()['status'],'ok');self.assertEqual(self.client.get(f'/patients/{self.e.pk}/mar').status_code,200)
    def test_new_order_retry_is_idempotent(self):
        self.client.force_login(self.doctor);key=str(uuid.uuid4())
        d={'medication':Medication.objects.get(name='Hydrocortisone cream').pk,'dose':1,'frequency':'Daily','request_id':key}
        before=self.e.medication_orders.count()
        self.assertEqual(self.post('order_med',**d).status_code,200)
        self.assertEqual(self.post('order_med',**d).status_code,200)
        self.assertEqual(self.e.medication_orders.count(),before+1)
        d['dose']=2;self.assertEqual(self.post('order_med',**d).status_code,409)
    def test_qr_barcode_access_is_scoped(self):
        r=self.client.get(f'/api/patients/{self.e.pk}/barcode/patient/0/')
        self.assertEqual(r.status_code,200);self.assertEqual(r['Content-Type'],'image/png')
        self.assertEqual(r['Cache-Control'],'private, no-store')
        other=Encounter.objects.exclude(nurse=self.nurse).first()
        self.assertEqual(self.client.get(f'/api/patients/{other.pk}/barcode/patient/0/').status_code,403)
    def test_valid_image_reencoded_and_protected(self):
        import tempfile
        with tempfile.TemporaryDirectory() as media:
            with override_settings(MEDIA_ROOT=__import__('pathlib').Path(media)):
                output=io.BytesIO();Image.new('RGB',(30,30),'blue').save(output,format='PNG')
                f=SimpleUploadedFile('synthetic.png',output.getvalue(),content_type='image/png')
                r=self.client.post(f'/api/patients/{self.e.pk}/images/',{'image':f,'synthetic':'true','description':'Synthetic blue square'})
                self.assertEqual(r.status_code,200);record=self.e.images.first()
                r=self.client.get(f'/api/images/{record.pk}/');self.assertEqual(r.status_code,200);r.close()
                self.client.force_login(User.objects.get(username='nurse02.demo'))
                self.assertEqual(self.client.get(f'/api/images/{record.pk}/').status_code,403)
    def test_session_expiry_and_private_cache_policy(self):
        self.assertEqual(settings.SESSION_COOKIE_AGE,1800)
        self.assertEqual(self.client.get('/api/bootstrap/')['Cache-Control'],'private, no-store')
        session=self.client.session;session.set_expiry(-1);session.save()
        self.assertEqual(self.client.get('/api/bootstrap/').status_code,401)
    @override_settings(DEMO_WARNING_THRESHOLDS={'spo2_low':99,'systolic_low':90,'temperature_high':38,'heart_rate_high':110})
    def test_configurable_demo_warning_threshold(self):
        r=self.post('vitals',**self.vital_data());self.assertEqual(r.status_code,200);self.assertTrue(r.json()['warning'])
    def test_order_dose_cannot_be_silently_rounded(self):
        self.client.force_login(self.doctor)
        before=self.e.medication_orders.count()
        for dose in ['0.001','2.555']:
            self.assertEqual(self.post('order_med',medication=Medication.objects.first().pk,dose=dose,frequency='Daily').status_code,422)
        self.assertEqual(self.e.medication_orders.count(),before)

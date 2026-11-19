"""The only clinical mutation boundary. Views authorize and invoke these transactions."""
from datetime import timedelta
from decimal import Decimal, InvalidOperation
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction
from django.utils import timezone
from .models import *

class WorkflowError(Exception):
    def __init__(self, message, status=422):
        self.message, self.status = message, status
        super().__init__(message)

def role(user):
    return user.profile.role if user.is_authenticated and hasattr(user, 'profile') else ''

def require_role(user, *allowed):
    if not user.is_active or role(user) not in allowed:
        raise WorkflowError('Your role is not authorized for this action.', 403)

def visible_encounters(user):
    q = Encounter.objects.select_related('patient','unit','nurse','attending')
    r = role(user)
    if r == 'admin': return q
    if r == 'charge': return q.filter(unit=user.profile.unit)
    if r == 'nurse': return q.filter(nurse=user)
    if r in ['assistant','phlebotomist','physician']: return q.filter(care_team=user).distinct()
    return q.none()

def encounter_for(user, pk):
    try: return visible_encounters(user).get(pk=pk)
    except (Encounter.DoesNotExist, ValueError, TypeError):
        raise WorkflowError('Patient record is unavailable or outside your assignment.', 403)

def audit(user, action, encounter=None, target=None, outcome='Success', metadata=None):
    return AuditEvent.objects.create(actor=user, role=role(user), action=action,
        encounter_id_snapshot=encounter.pk if encounter else None,
        target_type=type(target).__name__ if target else 'Encounter',
        target_id=str(target.pk if target else encounter.pk if encounter else ''),
        outcome=outcome, metadata=metadata or {})

def text_required(data, key, limit=5000):
    value = str(data.get(key, '')).strip()
    if not value: raise WorkflowError(f'{key.replace("_", " ").capitalize()} is required.')
    if len(value) > limit: raise WorkflowError(f'{key} exceeds {limit} characters.')
    return value

def numeric(data, key, low, high):
    try: value = Decimal(str(data.get(key, '')))
    except (InvalidOperation, TypeError): raise WorkflowError(f'{key} must be a number.')
    if not value.is_finite() or not low <= value <= high:
        raise WorkflowError(f'{key} must be between {low} and {high}.')
    return value

def prescribed_dose(data):
    value=numeric(data,'dose',Decimal('0.01'),100000)
    if value != value.quantize(Decimal('0.01')):
        raise WorkflowError('Dose supports up to two decimal places; no silent rounding is allowed.')
    return value

def identity(encounter, barcode):
    if barcode != encounter.patient.barcode:
        raise WorkflowError('Patient barcode does not match the selected patient. Scan the correct wristband.')

def complete_task(user, task, reason='Documentation saved'):
    if task and task.status not in ['Completed','Cancelled']:
        task.status = 'Completed'; task.save(update_fields=['status'])
        TaskHistory.objects.create(task=task, actor=user, status='Completed', reason=reason)

def complete_next(user, encounter, category):
    complete_task(user, encounter.tasks.filter(category=category).exclude(status__in=['Completed','Cancelled']).order_by('due_at').first())

def med_safety(schedule, data):
    order = schedule.order
    if schedule.status != 'Scheduled' or MedicationAdministration.objects.filter(schedule=schedule).exists():
        raise WorkflowError('This occurrence is already documented or cancelled. Open the updated MAR.',409)
    if order.status != 'Active': raise WorkflowError('The medication order is discontinued or cancelled.',409)
    now = timezone.now()
    if not order.starts_at <= now <= order.ends_at: raise WorkflowError('The medication order is not currently valid.',409)
    if schedule.due_at > now + timedelta(hours=1): raise WorkflowError('This occurrence is outside the demonstration administration window.',409)
    if order.medication.allergen and order.encounter.patient.allergies.filter(substance__iexact=order.medication.allergen).exists():
        raise WorkflowError('Allergy conflict. Administration is blocked; contact the simulated prescriber.',409)
    if numeric(data,'dose',0.001,100000) != order.dose: raise WorkflowError('Dose mismatch. Match the prescribed dose.')
    if data.get('route') != order.route: raise WorkflowError('Route mismatch. Match the prescribed route.')
    if order.requires_assessment or order.prn: text_required(data, 'assessment')

def get_schedule(encounter, data):
    try: return MedicationSchedule.objects.select_for_update().select_related('order__medication','order__encounter__patient').get(pk=data.get('id'),order__encounter=encounter)
    except (ObjectDoesNotExist, ValueError, TypeError): raise WorkflowError('Medication occurrence not found.',404)

@transaction.atomic
def clinical_action(user, encounter, action, data):
    """Every mutation, derived task, and success audit commit or roll back together."""
    encounter = Encounter.objects.select_for_update().get(pk=encounter.pk)
    if not visible_encounters(user).filter(pk=encounter.pk).exists():
        raise WorkflowError('Assignment changed. Refresh your patient list.',403)
    target = None
    result = {}
    if action in ['verify_med','administer','med_status']:
        require_role(user,'nurse','charge')
        schedule = get_schedule(encounter,data); target = schedule
        if action == 'med_status':
            status = data.get('status')
            if status not in ['Held','Refused','Not Given']: raise WorkflowError('Invalid MAR disposition.')
            reason = text_required(data,'reason')
            if schedule.status != 'Scheduled' or schedule.order.status != 'Active': raise WorkflowError('Occurrence is already closed or order inactive.',409)
            MedicationAdministration.objects.create(schedule=schedule,actor=user,actual_dose=0,route=schedule.order.route,status=status,reason=reason,verification_method='Disposition only')
            schedule.status=status; schedule.save()
            complete_task(user,Task.objects.filter(schedule=schedule).first(),reason)
        else:
            med_safety(schedule,data)
            identity(encounter,data.get('patient_barcode'))
            if data.get('medication_barcode') != schedule.order.medication.barcode:
                raise WorkflowError('Medication barcode mismatch or unknown barcode. Scan the ordered product.')
            if action == 'verify_med':
                v = Verification.objects.create(schedule=schedule,actor=user,expires_at=timezone.now()+timedelta(minutes=5),patient_barcode=data['patient_barcode'],medication_barcode=data['medication_barcode'])
                result['verification'] = str(v.pk)
                result['expires_at'] = v.expires_at.isoformat()
            else:
                try: v = Verification.objects.select_for_update().get(pk=data.get('verification'),schedule=schedule,actor=user,used=False)
                except (ObjectDoesNotExist, ValueError, TypeError, ValidationError): raise WorkflowError('Verify patient and medication before confirming administration.')
                if v.expires_at < timezone.now(): raise WorkflowError('Verification session expired. Scan both barcodes again.',409)
                if data.get('confirm') is not True: raise WorkflowError('Explicit confirmation is required.')
                target = MedicationAdministration.objects.create(schedule=schedule,actor=user,actual_dose=schedule.order.dose,route=schedule.order.route,status='Administered',assessment=data.get('assessment',''),notes=data.get('notes',''))
                schedule.status='Administered'; schedule.save()
                v.used=True; v.save()
                complete_task(user,Task.objects.filter(schedule=schedule).first())
                if schedule.order.prn:
                    Task.objects.get_or_create(source_key=f'prn-{target.pk}',defaults={'encounter':encounter,'title':'PRN reassessment · '+schedule.order.medication.name,'category':'Reassessment','due_at':timezone.now()+timedelta(minutes=60)})
    elif action == 'task':
        require_role(user,'nurse','charge','assistant','phlebotomist')
        target = Task.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
        if role(user) == 'phlebotomist' and target.category != 'Specimen': raise WorkflowError('This task is outside your role.',403)
        if role(user) == 'assistant' and target.category not in ['Vitals','Intake / output','Care','Specimen']: raise WorkflowError('This task requires a nurse.',403)
        status = data.get('status')
        if target.status in ['Completed','Cancelled']: raise WorkflowError('This task is closed.',409)
        if status not in ['In Progress','Completed','Deferred','Cancelled']: raise WorkflowError('Invalid task transition.')
        if status == 'Cancelled': require_role(user,'charge')
        if status == 'Completed' and target.category in ['Medication','Specimen','Vitals','Intake / output']: raise WorkflowError('Complete this task through its linked documentation workflow.')
        reason = text_required(data,'reason') if status in ['Completed','Deferred','Cancelled'] else str(data.get('reason','')).strip()[:5000]
        target.status=status; target.save()
        TaskHistory.objects.create(task=target,actor=user,status=status,reason=reason)
    elif action == 'vitals':
        require_role(user,'nurse','charge','assistant')
        bounds = {'heart_rate':(20,250),'systolic':(40,280),'diastolic':(20,180),'respiratory_rate':(4,70),'temperature':(30,43),'spo2':(30,100),'pain':(0,10),'oxygen_flow':(0,60),'weight':(1,500),'height':(30,250)}
        values = {k:float(numeric(data,k,*b)) for k,b in bounds.items() if k in data and str(data[k]) != ''}
        if any(k not in values for k in ['heart_rate','systolic','diastolic','respiratory_rate','temperature','spo2','pain']): raise WorkflowError('Complete all required vital sign fields.')
        if values['diastolic'] >= values['systolic']: raise WorkflowError('Diastolic pressure must be lower than systolic.')
        values['oxygen_method'] = data.get('oxygen_method','Room air')
        if values['oxygen_method'] not in ['Room air','Nasal cannula','Mask']: raise WorkflowError('Select a supported oxygen delivery method.')
        correction = None
        if data.get('correction_of'):
            require_role(user,'nurse','charge')
            correction = VitalObservation.objects.select_for_update().get(pk=data['correction_of'],encounter=encounter)
            if VitalObservation.objects.filter(correction_of=correction).exists():
                raise WorkflowError('This observation has already been corrected. Refresh and correct the latest revision.',409)
            text_required(data,'correction_reason')
        measured = correction.measured_at if correction else timezone.now()
        if data.get('measured_at'):
            from django.utils.dateparse import parse_datetime
            measured = parse_datetime(data['measured_at'])
            if measured and timezone.is_naive(measured): measured=timezone.make_aware(measured)
            if not measured or measured > timezone.now()+timedelta(minutes=5) or measured < encounter.admitted_at: raise WorkflowError('Measurement time must be during the encounter and not in the future.')
        target = VitalObservation.objects.create(encounter=encounter,actor=user,values=values,measured_at=measured,notes=data.get('notes',''),correction_of=correction,correction_reason=data.get('correction_reason',''))
        if correction:
            result['message'] = f'Correction saved: heart rate {values["heart_rate"]:g} bpm. Original observation retained.'
        result['observation_id'] = target.pk
        complete_next(user,encounter,'Vitals')
        thresholds = settings.DEMO_WARNING_THRESHOLDS
        abnormal = values['spo2'] < thresholds['spo2_low'] or values['systolic'] < thresholds['systolic_low'] or values['temperature'] >= thresholds['temperature_high'] or values['heart_rate'] > thresholds['heart_rate_high']
        if abnormal and encounter.nurse:
            Notification.objects.create(recipient=encounter.nurse,encounter=encounter,title='Observation outside demo warning thresholds',kind='Observation',priority='High',route=f'/patients/{encounter.pk}/flowsheets',event_key=f'vital-{target.pk}')
        result['warning'] = 'Outside demonstration thresholds. Review the saved observation.' if abnormal else ''
    elif action == 'io':
        require_role(user,'nurse','charge','assistant')
        direction=data.get('direction'); kind=data.get('kind')
        allowed={'Intake':['Oral fluids','IV fluids','Enteral feeding','Other intake'],'Output':['Urine','Emesis','Drain output','Other output']}
        if direction not in allowed or kind not in allowed[direction]: raise WorkflowError('Choose a valid intake/output category.')
        target=IntakeOutput.objects.create(encounter=encounter,actor=user,direction=direction,kind=kind,volume_ml=int(numeric(data,'volume_ml',1,10000)))
        complete_next(user,encounter,'Intake / output')
    elif action == 'assessment':
        require_role(user,'nurse','charge')
        category=data.get('category')
        if category not in ['Neurological','Cardiovascular','Respiratory','Gastrointestinal','Genitourinary','Skin','Mobility','Fall risk','Wound','Pain','Education','IV assessment']: raise WorkflowError('Unknown assessment category.')
        findings={'status':text_required(data,'finding',120),'detail':text_required(data,'detail')}
        if category == 'Pain':
            findings.update(score=float(numeric(data,'pain',0,10)),location=text_required(data,'location',100),quality=text_required(data,'quality',100),intervention=text_required(data,'intervention',200))
            Task.objects.create(encounter=encounter,title='Pain reassessment',category='Reassessment',due_at=timezone.now()+timedelta(minutes=60))
        target=Flowsheet.objects.create(encounter=encounter,actor=user,category=category,findings=findings)
        complete_next(user,encounter,'Assessment')
    elif action in ['lab_start','lab_collect','lab_transition']:
        require_role(user,'nurse','charge','assistant','phlebotomist')
        target=LaboratoryOrder.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
        if action == 'lab_start':
            identity(encounter,data.get('patient_barcode'))
            if target.status not in ['Ordered','Awaiting Collection']: raise WorkflowError('Collection already started or closed.',409)
            target.status='Collection In Progress'; target.save()
        elif action == 'lab_collect':
            identity(encounter,data.get('patient_barcode'))
            if data.get('label_barcode') != target.label: raise WorkflowError('Specimen label mismatch. Check the printed label.')
            if target.status != 'Collection In Progress': raise WorkflowError('Start collection first; this order may already be collected.',409)
            SpecimenCollection.objects.create(order=target,collector=user,site=text_required(data,'site',100),notes=data.get('notes',''),patient_barcode=data['patient_barcode'],label_barcode=data['label_barcode'])
            target.status='Collected'; target.save(); complete_task(user,target.task)
        else:
            require_role(user,'charge','phlebotomist')
            transitions={'Collected':['In Transit'],'In Transit':['Received'],'Received':['Resulted','Rejected']}
            state=data.get('status')
            if state not in transitions.get(target.status,[]): raise WorkflowError('Invalid specimen state transition.',409)
            if state in ['Resulted','Rejected']: target.result=text_required(data,'result',150)
            target.status=state; target.save()
    elif action in ['note','note_sign','note_edit']:
        require_role(user,'nurse','charge','physician')
        if action == 'note':
            parent=None
            if data.get('addendum_to'):
                parent=Note.objects.get(pk=data['addendum_to'],encounter=encounter,status='Signed')
            target=Note.objects.create(encounter=encounter,author=user,content=text_required(data,'content'),kind=data.get('kind','Nursing'),addendum_to=parent)
        else:
            target=Note.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
            if target.author_id != user.pk: raise WorkflowError('Only the original author can edit or sign this draft.',403)
            if target.status == 'Signed': raise WorkflowError('Signed notes are immutable. Create an addendum.',409)
            NoteRevision.objects.create(note=target,content=target.content,actor=user)
            if action == 'note_edit': target.content=text_required(data,'content')
            else: target.status='Signed'; target.signed_at=timezone.now()
            target.save()
    elif action == 'handoff':
        require_role(user,'nurse','charge')
        recipient=User.objects.get(pk=data.get('recipient'),is_active=True,profile__role__in=['nurse','charge'])
        if recipient == user: raise WorkflowError('Select a different incoming nurse.')
        if recipient.profile.unit_id != encounter.unit_id: raise WorkflowError('Incoming nurse must belong to this unit.')
        target=Handoff.objects.create(encounter=encounter,author=user,recipient=recipient,**{k:text_required(data,k) for k in ['situation','background','assessment','recommendation']})
        Notification.objects.create(recipient=recipient,encounter=encounter,title='Shift handoff awaiting acknowledgment',kind='Handoff',route=f'/handoffs',event_key=f'handoff-{target.pk}')
    elif action in ['lda','lda_update','lda_assess','lda_remove']:
        require_role(user,'nurse','charge')
        if action == 'lda':
            target=LineDrainAirway.objects.create(encounter=encounter,kind=text_required(data,'kind',60),location=text_required(data,'location',100),assessment=text_required(data,'assessment'))
        else:
            target=LineDrainAirway.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
            if target.status == 'Removed': raise WorkflowError('This device has been removed.',409)
            # Old clients must not remove devices through the combined assessment endpoint.
            if action in ['lda_update','lda_assess'] and data.get('remove') not in [None,False]:
                raise WorkflowError('Use Remove device and explicitly confirm removal.')
            if action == 'lda_remove' and data.get('confirm_removal') is not True:
                raise WorkflowError('Explicit device removal confirmation is required.')
            target.assessment=text_required(data,'assessment')
            if action == 'lda_remove': target.status='Removed'; target.removed_at=timezone.now()
            target.save()
        DeviceEvent.objects.create(device=target,actor=user,action='Placed' if action=='lda' else 'Removed' if action=='lda_remove' else 'Assessed',assessment=target.assessment,status=target.status)
    elif action == 'assignment':
        require_role(user,'charge','admin')
        nurse=User.objects.get(pk=data.get('nurse'),is_active=True,profile__role__in=['nurse','charge'],profile__unit=encounter.unit)
        previous=encounter.nurse_id
        encounter.nurse=nurse; encounter.save()
        if previous: encounter.care_team.remove(previous)
        encounter.care_team.add(nurse)
        target=encounter
        audit(user,'assignment_history',encounter,metadata={'previous':previous,'new':nurse.pk})
        Notification.objects.create(recipient=nurse,encounter=encounter,title='New patient assignment',kind='Assignment',route=f'/patients/{encounter.pk}/summary',event_key=f'assignment-{encounter.pk}-{uuid.uuid4()}')
    elif action in ['order_med','order_lab','order_cancel']:
        require_role(user,'physician')
        if action == 'order_med':
            med=Medication.objects.get(pk=data.get('medication'))
            target=MedicationOrder.objects.create(encounter=encounter,medication=med,dose=prescribed_dose(data),route=med.route,frequency=text_required(data,'frequency',60),prn=bool(data.get('prn')),indication=data.get('indication',''),starts_at=timezone.now(),ends_at=timezone.now()+timedelta(days=7),prescriber=user)
            occurrence=MedicationSchedule.objects.create(order=target,due_at=timezone.now())
            Task.objects.create(encounter=encounter,title=med.name,category='Medication',due_at=occurrence.due_at,schedule=occurrence)
        elif action == 'order_lab':
            task=Task.objects.create(encounter=encounter,title=text_required(data,'test',100),category='Specimen',due_at=timezone.now())
            specimen_type=data.get('specimen_type')
            if specimen_type not in ['Blood','Urine','Swab','Stool']: raise WorkflowError('Invalid specimen type.')
            target=LaboratoryOrder.objects.create(encounter=encounter,test=task.title,specimen_type=specimen_type,instructions=text_required(data,'instructions'),prescriber=user,label=f'SPC-SYN-{uuid.uuid4().hex[:12]}',task=task)
        else:
            target=MedicationOrder.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
            target.status='Discontinued'; target.save()
            for schedule in target.schedules.filter(status='Scheduled'):
                schedule.status='Cancelled'; schedule.save()
                task=Task.objects.filter(schedule=schedule).first()
                if task:
                    task.status='Cancelled';task.save()
                    TaskHistory.objects.create(task=task,actor=user,status='Cancelled',reason=text_required(data,'reason'))
        if encounter.nurse:
            Notification.objects.get_or_create(event_key=f'order-{type(target).__name__}-{target.pk}-{action}',defaults={'recipient':encounter.nurse,'encounter':encounter,'title':'Simulated order updated','kind':'Order','route':f'/patients/{encounter.pk}/orders'})
    elif action in ['blood_verify','blood_second','blood_start','blood_complete','blood_reaction']:
        require_role(user,'nurse','charge')
        target=BloodOrder.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
        if action in ['blood_verify','blood_second']:
            identity(encounter,data.get('patient_barcode'))
            if data.get('product_barcode') != target.barcode: raise WorkflowError('Blood product barcode mismatch.')
            if not target.compatible: raise WorkflowError('Synthetic compatibility flag is not satisfied. Blocked.',409)
            if action == 'blood_verify':
                if target.status != 'Ordered': raise WorkflowError('Already verified.',409)
                target.first_verifier=user; target.status='Awaiting second'
            else:
                if target.status != 'Awaiting second' or target.first_verifier_id == user.pk: raise WorkflowError('A different authenticated authorized user must verify.',403)
                target.second_verifier=user; target.status='Verified'
        elif action == 'blood_start':
            if target.status != 'Verified' or not target.second_verifier_id: raise WorkflowError('Two-person verification is required.',409)
            if not encounter.vitals.filter(measured_at__gte=timezone.now()-timedelta(minutes=30)).exists(): raise WorkflowError('Record baseline vital signs within 30 minutes before starting.')
            target.status='In Progress'; target.started_at=timezone.now()
        else:
            if target.status != 'In Progress': raise WorkflowError('Blood administration is not in progress.',409)
            if action == 'blood_reaction': target.status='Stopped'; target.reaction=text_required(data,'reaction')
            else:
                if not encounter.vitals.filter(measured_at__gte=target.started_at).exists(): raise WorkflowError('Record monitoring vital signs before completion.')
                target.status='Completed'
            target.completed_at=timezone.now()
        target.save()
    elif action in ['operation','operation_update']:
        require_role(user,'nurse','charge','assistant','admin')
        if action == 'operation':
            if data.get('kind') not in ['Transport','Cleaning']: raise WorkflowError('Invalid request type.')
            target=OperationalRequest.objects.create(encounter=encounter,kind=data['kind'],origin=encounter.room,destination=text_required(data,'destination',100),priority=data.get('priority','Routine'))
        else:
            target=OperationalRequest.objects.select_for_update().get(pk=data.get('id'),encounter=encounter)
            transitions={'Requested':['Assigned','Cancelled'],'Assigned':['In Progress','Cancelled'],'In Progress':['Completed','Cancelled']}
            status=data.get('status')
            if status not in transitions.get(target.status,[]): raise WorkflowError('Invalid operational transition.',409)
            target.status=status; target.assigned=user
            if status=='In Progress': target.pickup_at=timezone.now()
            if status=='Completed': target.completed_at=timezone.now()
            target.save()
    else: raise WorkflowError('Unknown workflow.',404)
    audit(user,action,encounter,target)
    return {'ok':True,'message':'Saved successfully.',**result}

@transaction.atomic
def acknowledge_handoff(user, pk):
    target=Handoff.objects.select_for_update().get(pk=pk,recipient=user)
    require_role(user,'nurse','charge')
    if target.acknowledged_at: raise WorkflowError('Handoff already acknowledged.',409)
    target.acknowledged_at=timezone.now();target.save()
    audit(user,'handoff_acknowledged',target.encounter,target)
    return {'ok':True,'message':'Handoff acknowledged. Assignment changes require a charge nurse.'}

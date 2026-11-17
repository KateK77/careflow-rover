"""Deterministic identities; timestamps are relative to seeding time, never real records."""
from datetime import date, timedelta
from django.conf import settings
from django.contrib.auth.models import User
from django.db import transaction
from django.utils import timezone
from .models import *
from .services import audit, WorkflowError

DEMO_PASSWORD = 'CareFlow-Demo!2026'
SCENARIOS = [
 ('Community-acquired pneumonia','Cough and shortness of breath',['Pneumonia','Reduced activity tolerance'],['Azithromycin','Guaifenesin','Albuterol','Acetaminophen','Enoxaparin']),
 ('Type 2 diabetes management','Elevated glucose and fatigue',['Type 2 diabetes','Hyperglycemia'],['Insulin lispro','Insulin glargine','Metformin','Acetaminophen','Enoxaparin']),
 ('Postoperative recovery','Recovery after abdominal surgery',['Postoperative pain','Impaired mobility'],['Cefazolin','Ondansetron','Docusate','Acetaminophen','Enoxaparin']),
 ('Acute heart failure','Dyspnea and lower extremity edema',['Heart failure','Fluid retention'],['Furosemide','Metoprolol','Lisinopril','Acetaminophen','Enoxaparin']),
 ('Chronic kidney disease','Fatigue and renal monitoring',['CKD','Hypertension'],['Amlodipine','Sodium bicarbonate','Sevelamer','Acetaminophen','Heparin']),
 ('Urinary tract infection','Dysuria and fever',['Urinary tract infection'],['Ceftriaxone','Ondansetron','Docusate','Acetaminophen','Enoxaparin']),
 ('COPD exacerbation','Wheezing and increased sputum',['COPD','Hypoxemia'],['Albuterol','Prednisone','Azithromycin','Acetaminophen','Enoxaparin']),
 ('Orthopedic injury','Recovery following fracture repair',['Fracture','Impaired mobility'],['Cefazolin','Docusate','Ondansetron','Acetaminophen','Enoxaparin']),
 ('Sepsis evaluation','Fever and suspected infection',['Suspected infection','Fever'],['Ceftriaxone','Sodium chloride infusion','Ondansetron','Acetaminophen','Heparin']),
 ('General medical admission','Weakness and deconditioning',['Deconditioning','Reduced appetite'],['Multivitamin','Docusate','Pantoprazole','Acetaminophen','Enoxaparin']),
]
PRODUCTS = {
 'Azithromycin':(500,'mg','PO',''), 'Guaifenesin':(600,'mg','PO',''), 'Albuterol':(2.5,'mg','Inhaled',''),
 'Acetaminophen':(650,'mg','PO',''), 'Enoxaparin':(40,'mg','Subcutaneous',''),
 'Insulin lispro':(4,'units','Subcutaneous',''), 'Insulin glargine':(12,'units','Subcutaneous',''), 'Metformin':(500,'mg','PO',''),
 'Cefazolin':(1000,'mg','IV','Cefazolin'), 'Ondansetron':(4,'mg','IV',''), 'Docusate':(100,'mg','PO',''),
 'Furosemide':(20,'mg','IV',''), 'Metoprolol':(25,'mg','PO',''), 'Lisinopril':(5,'mg','PO',''),
 'Amlodipine':(5,'mg','PO',''), 'Sodium bicarbonate':(650,'mg','PO',''), 'Sevelamer':(800,'mg','PO',''),
 'Heparin':(5000,'units','Subcutaneous',''), 'Ceftriaxone':(1000,'mg','IV',''), 'Prednisone':(40,'mg','PO',''),
 'Sodium chloride infusion':(75,'mL/h','IV',''), 'Multivitamin':(1,'tablet','PO',''), 'Pantoprazole':(40,'mg','PO',''),
 'Amoxicillin':(500,'mg','PO','Penicillin'), 'Hydrocortisone cream':(1,'application','Topical',''), 'Vitamin B12':(1000,'mcg','Intramuscular',''),
}
NAMES=['Emily Carter','James Wilson','Olivia Martinez','Robert Chen','Margaret Davis','David Thompson','Sophia Patel','William Brooks','Isabella Nguyen','Henry Lewis','Amelia Scott','Benjamin Hall','Charlotte Young','Daniel Allen','Evelyn King','Michael Wright','Harper Green','Alexander Baker','Abigail Adams','Samuel Nelson','Elizabeth Hill','Joseph Campbell','Sofia Mitchell','Matthew Roberts','Avery Turner','Andrew Phillips','Ella Parker','Joshua Evans','Grace Edwards','Christopher Collins','Chloe Stewart','Nathan Morris','Victoria Rogers','Ryan Reed','Lily Cook','Thomas Morgan','Nora Bell','Charles Murphy','Hannah Bailey','Jack Rivera']

@transaction.atomic
def seed_demo(reset=False,actor=None):
    if not settings.DEMO_MODE: raise WorkflowError('Demo seeding is disabled.')
    existing=Patient.objects.filter(is_demo=True,mrn__startswith='SYN-')
    if existing.exists() and not reset: return {'message':'Demo already seeded. No records changed.'}
    if reset:
        # Refuse to cross a boundary into non-demo records through self references.
        if Note.objects.filter(addendum_to__encounter__patient__in=existing).exclude(encounter__patient__in=existing).exists() or VitalObservation.objects.filter(correction_of__encounter__patient__in=existing).exclude(encounter__patient__in=existing).exists():
            raise WorkflowError('Reset refused: non-demo records reference the demo dataset.')
        Note.objects.filter(encounter__patient__in=existing).update(addendum_to=None)
        VitalObservation.objects.filter(encounter__patient__in=existing).update(correction_of=None)
        # Uploaded files are removed only when their demo database records are committed deleted.
        paths=list(ClinicalImage.objects.filter(encounter__patient__in=existing).values_list('image',flat=True))
        existing.delete()
        def remove_files():
            root=settings.MEDIA_ROOT.resolve()
            for name in paths:
                path=(root/name).resolve()
                if path.is_relative_to(root): path.unlink(missing_ok=True)
        transaction.on_commit(remove_files)
        Conversation.objects.filter(encounter__isnull=True,is_demo=True).delete()
    units=[Unit.objects.get_or_create(name=n)[0] for n in ['Medical-Surgical','Cardiology','Orthopedics']]
    users={}
    def account(username,name,r,unit):
        u,created=User.objects.get_or_create(username=username)
        if not created and (not hasattr(u,'profile') or not u.profile.is_demo): raise WorkflowError('A non-demo user owns reserved demo username '+username)
        if created:
            u.first_name,u.last_name=name.split(' ',1);u.set_password(DEMO_PASSWORD);u.save()
            Profile.objects.create(user=u,role=r,unit=unit,is_demo=True)
        users[username]=u
        return u
    nurse=account('nurse.demo','Sarah Miller','nurse',units[0])
    assistant=account('assistant.demo','Alex Rivera','assistant',units[0])
    charge=account('charge.demo','Morgan Taylor','charge',units[0])
    phleb=account('phlebotomist.demo','Jamie Woods','phlebotomist',units[0])
    doctor=account('physician.demo','Audrey Lee','physician',units[0])
    admin=account('admin.demo','Demo Administrator','admin',units[0])
    nurses=[nurse]+[account(f'nurse{i:02}.demo',f'Jordan Nurse{i:02}','nurse',units[(i-1)%3]) for i in range(1,12)]
    assistants=[assistant]+[account(f'assistant{i}.demo',f'Casey Tech{i}','assistant',units[i%3]) for i in range(1,4)]
    doctors=[doctor]+[account(f'physician{i}.demo',f'Taylor Physician{i}','physician',units[i]) for i in range(1,3)]
    account('phlebotomist1.demo','Robin Wells','phlebotomist',units[1])
    account('charge1.demo','Drew Foster','charge',units[1])
    catalog={}
    for name,(dose,unit,route,allergen) in PRODUCTS.items():
        barcode='MED-SYN-'+name.upper().replace(' ','-')+'-'+str(dose)
        catalog[name]=Medication.objects.get_or_create(barcode=barcode,defaults={'name':name,'generic_name':name,'unit':unit,'route':route,'allergen':allergen})[0]
    now=timezone.now().replace(second=0,microsecond=0)
    encounters=[]
    for i,name in enumerate(NAMES):
        u=units[min(i//14,2)];scenario=SCENARIOS[i%10]
        assigned=nurse if i<8 else next(n for n in nurses[1:] if n.profile.unit_id==u.pk)
        attending=doctors[units.index(u)]
        p=Patient.objects.create(mrn=f'SYN-{10027+i}',name=name,dob=date(1958+i%35,1+i%12,5+i%20),sex='Female' if i%2==0 else 'Male',history='Synthetic history: '+', '.join(scenario[2]),surgical_history='Recent procedure documented in admission summary.' if i%10 in [2,7] else 'No major prior surgery in this synthetic record.')
        e=Encounter.objects.create(patient=p,unit=u,room=str(412+i),bed='B' if i%2==0 else 'A',diagnosis=scenario[0],complaint=scenario[1],problems=scenario[2],attending=attending,nurse=assigned,admitted_at=now-timedelta(days=3),warnings=['Fall risk']+(['Contact precautions'] if i%7==0 else []))
        encounters.append(e);e.care_team.add(assigned,attending,*[a for a in assistants if a.profile.unit_id==u.pk])
        if u==units[0]: e.care_team.add(phleb,charge)
        if i%4==0: Allergy.objects.create(patient=p,substance='Penicillin',reaction='Rash',severity='High')
        for j,med_name in enumerate(scenario[3]):
            # First patient carries a deliberate allergy-conflict order, never previously given.
            if i==0 and j==4: med_name='Amoxicillin'
            product=catalog[med_name];dose=PRODUCTS[med_name][0]
            order=MedicationOrder.objects.create(encounter=e,medication=product,dose=dose,route=product.route,frequency='Every 6 hours as needed' if j==3 else 'Per simulation schedule',prn=j==3,indication='Pain or fever' if j==3 else '',requires_assessment='Insulin' in med_name,starts_at=now-timedelta(days=3),ends_at=now+timedelta(days=5),prescriber=attending,status='Discontinued' if i==0 and j==2 else 'Active')
            for k in range(2 if (i*5+j)%2==0 else 1):
                if i==0 and j==4: continue
                s=MedicationSchedule.objects.create(order=order,due_at=now-timedelta(hours=24+k*12),status='Administered')
                MedicationAdministration.objects.create(schedule=s,actor=assigned,actual_dose=dose,route=product.route,status='Administered',assessment='Synthetic pre-administration assessment documented.',administered_at=s.due_at)
            due=now-timedelta(minutes=90 if j==0 else 10) if j<3 else now+timedelta(minutes=30)
            s=MedicationSchedule.objects.create(order=order,due_at=due)
            Task.objects.create(encounter=e,title=product.name,category='Medication',due_at=due,priority='High' if j==0 else 'Routine',schedule=s,status='Cancelled' if order.status=='Discontinued' else 'Scheduled')
        for j in range(5):
            VitalObservation.objects.create(encounter=e,actor=assigned,measured_at=now-timedelta(hours=j*4),values={'heart_rate':92+i%12-j,'systolic':118+i%10,'diastolic':72+i%8,'respiratory_rate':20 if i%10 in [0,6] else 16,'temperature':38.2 if i==0 and j==0 else 37.1,'spo2':91 if i==0 and j==0 else 96,'pain':3,'oxygen_method':'Nasal cannula' if i%10 in [0,6] else 'Room air','oxygen_flow':2 if i%10 in [0,6] else 0,'weight':72,'height':168})
        for category,title in [('Vitals','Record vital signs'),('Assessment','Head-to-toe assessment'),('Intake / output','Document fluid balance'),('Care','Safety rounds')]:
            Task.objects.create(encounter=e,title=title,category=category,due_at=now+timedelta(minutes=15))
        for j in range(2):
            test='Complete blood count' if j==0 else 'Urinalysis' if i%10==5 else 'Basic metabolic panel'
            task=Task.objects.create(encounter=e,title=test,category='Specimen',due_at=now+timedelta(minutes=30))
            lab=LaboratoryOrder.objects.create(encounter=e,test=test,specimen_type='Urine' if test=='Urinalysis' else 'Blood',instructions='Verify wristband and synthetic label. Use the indicated collection container.',prescriber=attending,label=f'SPC-SYN-{10027+i}-{j+1}',task=task,status='Resulted' if j==1 else 'Awaiting Collection',result='Synthetic result: within demonstration range' if j==1 else '')
            if j==1:
                SpecimenCollection.objects.create(order=lab,collector=assigned,site='Bedside synthetic collection',collected_at=now-timedelta(hours=2),patient_barcode=p.barcode,label_barcode=lab.label)
                task.status='Completed';task.save()
        Note.objects.create(encounter=e,author=assigned,content='Patient alert and oriented. '+scenario[1]+'. Plan reviewed; safety precautions maintained.',status='Signed',signed_at=now-timedelta(hours=1))
        LineDrainAirway.objects.create(encounter=e,kind='Peripheral IV',location='Left forearm',assessment='Site clean and dry; dressing intact.')
        IntakeOutput.objects.create(encounter=e,actor=assigned,direction='Intake',kind='Oral fluids',volume_ml=300)
        IntakeOutput.objects.create(encounter=e,actor=assigned,direction='Output',kind='Urine',volume_ml=250)
        audit(assigned,'admission',e,metadata={'summary':scenario[0]})
        if i<20:
            recipient=next(n for n in nurses if n.profile.unit_id==u.pk and n.pk!=assigned.pk)
            Handoff.objects.create(encounter=e,author=assigned,recipient=recipient,situation=scenario[0],background='Admitted for '+scenario[1].lower(),assessment='See latest observations; monitor symptoms.',recommendation='Review pending medications, specimens, and follow-up tasks.')
        if i<5:
            c=Conversation.objects.create(title=f'{name} · Care team',encounter=e,is_demo=True);c.participants.add(assigned,attending,charge)
            for j in range(10):
                Message.objects.create(conversation=c,sender=assigned if j%2==0 else attending,content=['Please review the latest observations.','Thank you. I will review the chart.'][j%2],at=now-timedelta(minutes=60-j*5))
    # A separate general team conversation is valid for all demo roles.
    c=Conversation.objects.create(title='[Demo] Unit coordination',is_demo=True);c.participants.add(nurse,assistant,charge,phleb,doctor)
    BloodOrder.objects.create(encounter=encounters[0],product='Synthetic red blood cells · unit 001',barcode='BLD-SYN-001',compatible=True)
    BloodOrder.objects.create(encounter=encounters[1],product='Synthetic incompatibility scenario',barcode='BLD-SYN-002',compatible=False)
    Notification.objects.create(recipient=nurse,encounter=encounters[0],title='Review overdue medications',kind='Medication',priority='High',route=f'/patients/{encounters[0].pk}/mar',event_key=f'seed-{encounters[0].pk}')
    # Fill the two intentionally omitted allergy-conflict historical events with safe occurrences.
    for offset in [60,72]:
        order=encounters[1].medication_orders.first()
        s=MedicationSchedule.objects.create(order=order,due_at=now-timedelta(hours=offset),status='Administered')
        MedicationAdministration.objects.create(schedule=s,actor=nurse,actual_dose=order.dose,route=order.route,status='Administered',assessment='Synthetic glucose assessment recorded.',administered_at=s.due_at)
    audit(actor or admin,'demo_reset' if reset else 'demo_seed',metadata={'patients':40,'scope':'SYN demo patients only; audit retained'})
    return {'message':'Seeded 40 synthetic patients.'}

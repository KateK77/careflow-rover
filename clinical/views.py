import hashlib
import io
import json
import uuid
from datetime import timedelta
from functools import wraps
from pathlib import Path
from PIL import Image
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist, ValidationError
from django.core.files.base import ContentFile
from django.db import IntegrityError, OperationalError, transaction, connection
from django.db.models import Q
from django.http import JsonResponse, FileResponse, HttpResponse
from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST
from .models import *
from .services import *

def api(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated: return JsonResponse({'error':'Your session expired. Sign in again.','kind':'authentication'},status=401)
        try: return view(request,*args,**kwargs)
        except WorkflowError as exc:
            audit(request.user,'request_rejected',outcome='Denied' if exc.status==403 else 'Validation failure',metadata={'path':request.path,'reason':exc.message})
            return JsonResponse({'error':exc.message,'kind':'authorization' if exc.status==403 else 'conflict' if exc.status==409 else 'validation'},status=exc.status)
        except (ObjectDoesNotExist,ValueError,TypeError,KeyError,ValidationError,json.JSONDecodeError):
            return JsonResponse({'error':'Record not found or input is invalid. Refresh and review your entries.','kind':'validation'},status=422)
        except IntegrityError:
            return JsonResponse({'error':'This record has already been saved. Refresh to see its current state.','kind':'conflict'},status=409)
        except OperationalError:
            return JsonResponse({'error':'Database is busy or unavailable. Retry shortly; check the saved state first.','kind':'server'},status=503)
    return wrapped

def health(request):
    try:
        with connection.cursor() as cursor: cursor.execute('SELECT 1')
        return JsonResponse({'status':'ok','application':'CareFlow Rover','synthetic_only':True})
    except OperationalError: return JsonResponse({'status':'unavailable'},status=503)

@ensure_csrf_cookie
def sign_in(request):
    if request.user.is_authenticated: return redirect('/')
    error=''
    if request.method == 'POST':
        username=request.POST.get('username','')[:150]
        key=hashlib.sha256((request.META.get('REMOTE_ADDR','')+'|'+username.lower()).encode()).hexdigest()
        attempt,_=LoginAttempt.objects.get_or_create(key=key)
        if attempt.failures>=10 and attempt.updated_at>timezone.now()-timedelta(minutes=10):
            error='Too many attempts. Please wait 10 minutes before trying again.'
        else:
            user=authenticate(request,username=username,password=request.POST.get('password',''))
            if user and hasattr(user,'profile'):
                attempt.delete();login(request,user);audit(user,'sign_in')
                return redirect('/')
            if attempt.updated_at<timezone.now()-timedelta(minutes=10): attempt.failures=0
            attempt.failures+=1;attempt.updated_at=timezone.now();attempt.save()
            error='Invalid username or password, or account is inactive.'
    demo_people=[]
    if settings.DEMO_MODE:
        demo_people=[{'role':key,'label':label,'people':User.objects.filter(is_active=True,profile__is_demo=True,profile__role=key).order_by('first_name','username')} for key,label in ROLES]
    return render(request,'login.html',{'error':error,'demo':settings.DEMO_MODE,'roles':ROLES,'demo_people':demo_people})

@require_POST
def sign_out(request):
    if request.user.is_authenticated: audit(request.user,'sign_out')
    logout(request);return redirect('/login/')

@login_required
@ensure_csrf_cookie
def shell(request, path=''):
    return render(request,'app.html')

def user_data(u):
    return {'id':u.pk,'username':u.username,'name':u.get_full_name() or u.username,'role':role(u),'unit':u.profile.unit_id if hasattr(u,'profile') else None,'availability':u.profile.availability if hasattr(u,'profile') else ''}

def rows(q, fields=None): return list(q.values(*fields)) if fields else list(q.values())

def patient_data(e):
    return {'id':e.pk,'patient_id':e.patient_id,'name':e.patient.name,'mrn':e.patient.mrn,'dob':e.patient.dob,'age':e.patient.age,'sex':e.patient.sex,'barcode':e.patient.barcode,'unit':e.unit.name,'unit_id':e.unit_id,'room':e.room,'bed':e.bed,'diagnosis':e.diagnosis,'complaint':e.complaint,'problems':e.problems,'nurse':e.nurse.get_full_name() if e.nurse else 'Unassigned','nurse_id':e.nurse_id,'attending':e.attending.get_full_name(),'admitted_at':e.admitted_at,'status':e.status,'code_status':e.code_status,'warnings':e.warnings,'allergies':rows(e.patient.allergies.all()),'task_count':sum(t.is_open for t in e.tasks.select_related('schedule__order').exclude(status__in=['Completed','Cancelled']))}

def task_data(t):
    return {'id':t.pk,'encounter':t.encounter_id,'patient':t.encounter.patient.name,'room':t.encounter.room,'title':t.title,'category':t.category,'due_at':t.due_at,'priority':t.priority,'status':t.display_status,'stored_status':t.status,'is_open':t.is_open,'schedule':t.schedule_id,'history':[{**h,'actor':user_data(event.actor)} for event in t.history.select_related('actor__profile').order_by('-at','-pk') for h in [{'id':event.pk,'actor_id':event.actor_id,'status':event.status,'reason':event.reason,'at':event.at}]]}

@api
def bootstrap(request):
    es=visible_encounters(request.user)
    return JsonResponse({'user':user_data(request.user),'units':rows(Unit.objects.all()),'staff':[user_data(u) for u in User.objects.filter(is_active=True,profile__isnull=False).select_related('profile')],'patients':[patient_data(e) for e in es.order_by('room')],'tasks':[task_data(t) for t in Task.objects.filter(encounter__in=es).select_related('encounter__patient','schedule__order').order_by('due_at')],'catalog':rows(Medication.objects.all()),'notifications':notifications_for(request.user),'demo':settings.DEMO_MODE,'thresholds':settings.DEMO_WARNING_THRESHOLDS})

def notifications_for(user):
    # Handoff recipients may read the SBAR snapshot before receiving a chart assignment.
    q=Notification.objects.filter(recipient=user).filter(Q(encounter__in=visible_encounters(user))|Q(encounter__isnull=True)|Q(kind='Handoff'))
    result=rows(q.order_by('-at')[:100])
    allowed = {c.pk:c.title for c in conversations_for(user)}
    for n in result:
        if n['kind'] != 'Message': continue
        parts = n['event_key'].split('-')
        message_id = int(parts[1]) if len(parts)>=3 and parts[0]=='message' and parts[1].isdigit() else None
        message = Message.objects.filter(pk=message_id).first() if message_id else None
        # A recorded source is authoritative. Never fall back to a different route
        # when that source was deleted or access has been revoked.
        route_id = n['route'].removeprefix('/chat/').strip('/')
        conversation_id = message.conversation_id if message else (int(route_id) if not message_id and n['route'].startswith('/chat/') and route_id.isdigit() else None)
        n['conversation_title'] = allowed.get(conversation_id)
        n['route'] = f'/chat/{conversation_id}' if n['conversation_title'] is not None else '/chat/unavailable'
    return result

@api
def chart(request, pk):
    e=encounter_for(request.user,pk)
    if request.GET.get('audit')=='1': audit(request.user,'chart_opened',e)
    meds=[]
    for s in MedicationSchedule.objects.filter(order__encounter=e).select_related('order__medication','order__prescriber').order_by('-due_at'):
        o=s.order
        meds.append({'id':s.pk,'order_id':o.pk,'name':o.medication.name,'generic_name':o.medication.generic_name,'dose':o.dose,'unit':o.medication.unit,'route':o.route,'frequency':o.frequency,'due_at':s.due_at,'status':s.display_status,'stored_status':s.status,'is_open':s.is_open,'availability':o.availability,'order_status':o.status,'barcode':o.medication.barcode,'prn':o.prn,'indication':o.indication,'requires_assessment':o.requires_assessment,'starts_at':o.starts_at,'ends_at':o.ends_at,'prescriber':o.prescriber.get_full_name(),'history':rows(MedicationAdministration.objects.filter(schedule=s))})
    return JsonResponse({'patient':patient_data(e),'history':e.patient.history,'surgical_history':e.patient.surgical_history,'care_team':[user_data(u) for u in e.care_team.all()],'medications':meds,'vitals':rows(e.vitals.order_by('-measured_at','-created_at','-pk')),'flowsheets':rows(e.flowsheets.order_by('-at')),'io':rows(e.io_entries.order_by('-at')),'labs':[{**r,'collection':rows(SpecimenCollection.objects.filter(order_id=r['id']))} for r in rows(e.labs.order_by('-created_at'))],'notes':[{**r,'revisions':rows(NoteRevision.objects.filter(note_id=r['id']))} for r in rows(e.notes.order_by('-at'))],'handoffs':rows(e.handoffs.order_by('-at')),'ldas':[{**r,'events':rows(DeviceEvent.objects.filter(device_id=r['id']).order_by('-at','-pk'))} for r in rows(e.ldas.order_by('-placed_at'))],'images':rows(e.images.order_by('-at'),['id','description','at','author_id']),'blood':rows(e.blood_orders.all()),'operations':rows(e.operations.order_by('-at')),'timeline':rows(AuditEvent.objects.filter(encounter_id_snapshot=e.pk,outcome='Success').exclude(action='chart_opened').order_by('-at')[:100]),'tasks':[task_data(t) for t in e.tasks.select_related('schedule__order').order_by('due_at')]})

@api
@require_POST
def action(request):
    data=json.loads(request.body)
    if not isinstance(data,dict): raise WorkflowError('Expected a JSON object.')
    name=data.get('action')
    if name=='handoff_ack': return JsonResponse(acknowledge_handoff(request.user,data.get('id')))
    if name=='notification_read':
        q=Notification.objects.filter(recipient=request.user)
        if data.get('id'): q=q.filter(pk=data['id'])
        q.update(read_at=timezone.now())
        return JsonResponse({'ok':True,'message':'Notifications marked as read.'})
    if name=='availability':
        status=data.get('status')
        if status not in ['Available','Busy','Away']: raise WorkflowError('Invalid availability.')
        request.user.profile.availability=status;request.user.profile.save()
        return JsonResponse({'ok':True,'message':'Availability updated.'})
    if name=='user_status':
        require_role(request.user,'admin')
        u=User.objects.get(pk=data['id'],profile__is_demo=True)
        if u==request.user: raise WorkflowError('You cannot deactivate your current account.')
        u.is_active=bool(data.get('active'));u.save();audit(request.user,'user_status',target=u,metadata={'active':u.is_active})
        return JsonResponse({'ok':True,'message':'Account status updated.'})
    if name=='demo_reset':
        require_role(request.user,'admin')
        if not settings.DEMO_MODE or data.get('confirmation')!='RESET SYNTHETIC DATA': raise WorkflowError('Type RESET SYNTHETIC DATA exactly. Demo mode must be enabled.')
        from .seed import seed_demo
        seed_demo(reset=True,actor=request.user)
        return JsonResponse({'ok':True,'message':'Synthetic records restored. Existing audit history retained.'})
    e=encounter_for(request.user,data.get('encounter'))
    if name in ['order_med','order_lab']:
        key=data.get('request_id')
        if not key: raise WorkflowError('A request identifier is required. Reopen the order form.')
        fingerprint=hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()
        with transaction.atomic():
            receipt=MutationReceipt.objects.select_for_update().filter(key=key,actor=request.user).first()
            if receipt:
                if receipt.fingerprint!=fingerprint: raise WorkflowError('Request identifier was reused with changed data. Reopen the form.',409)
                return JsonResponse(receipt.response)
            result=clinical_action(request.user,e,name,data)
            MutationReceipt.objects.create(key=key,actor=request.user,fingerprint=fingerprint,response=result)
            return JsonResponse(result)
    return JsonResponse(clinical_action(request.user,e,name,data))

@api
def handoffs(request):
    q=Handoff.objects.filter(Q(recipient=request.user)|Q(author=request.user)).select_related('encounter__patient','author','recipient').order_by('-at')
    return JsonResponse({'handoffs':[{**r,'patient':Handoff.objects.get(pk=r['id']).encounter.patient.name} for r in rows(q)]})

def conversations_for(user):
    return Conversation.objects.filter(participants=user).filter(Q(encounter__isnull=True)|Q(encounter__in=visible_encounters(user))).distinct()

@api
def chat(request):
    return JsonResponse({'conversations':[{'id':c.pk,'title':c.title,'encounter':c.encounter_id,'participants':list(c.participants.values_list('id',flat=True)),'unread':c.messages.exclude(read_by=request.user).exclude(sender=request.user).count(),'messages':[{**m,'read_by':list(Message.objects.get(pk=m['id']).read_by.values_list('id',flat=True))} for m in rows(c.messages.order_by('at'))]} for c in conversations_for(request.user)]})

@api
@require_POST
def chat_write(request):
    data=json.loads(request.body)
    with transaction.atomic():
        if data.get('action')=='create':
            members=User.objects.filter(pk__in=data.get('participants',[]),is_active=True,profile__isnull=False)
            if not members.exists(): raise WorkflowError('Select at least one recipient.')
            e=encounter_for(request.user,data['encounter']) if data.get('encounter') else None
            if e and any(not visible_encounters(u).filter(pk=e.pk).exists() for u in members): raise WorkflowError('All recipients must have access to this patient.',403)
            c=Conversation.objects.create(title=text_required(data,'title',120),encounter=e)
            c.participants.add(request.user,*members)
            audit(request.user,'conversation_created',e,c)
            return JsonResponse({'ok':True,'id':c.pk,'message':'Conversation created.'})
        c=conversations_for(request.user).get(pk=data.get('id'))
        if data.get('action')=='read':
            for m in c.messages.exclude(read_by=request.user): m.read_by.add(request.user)
            return JsonResponse({'ok':True})
        m=Message.objects.create(conversation=c,sender=request.user,content=text_required(data,'content',4000));m.read_by.add(request.user)
        for u in c.participants.exclude(pk=request.user.pk):
            Notification.objects.create(recipient=u,encounter=c.encounter,title='New secure message',kind='Message',route=f'/chat/{c.pk}',event_key=f'message-{m.pk}-{u.pk}')
        audit(request.user,'message_sent',c.encounter,m)
        return JsonResponse({'ok':True,'message':'Message delivered.'})

@api
def audit_log(request):
    require_role(request.user,'admin')
    q=AuditEvent.objects.all()
    term=request.GET.get('q','')[:120]
    if term: q=q.filter(Q(action__icontains=term)|Q(outcome__icontains=term)|Q(actor__username__icontains=term)|Q(target_id=term))
    return JsonResponse({'events':rows(q.order_by('-at')[:300]),'users':[{**user_data(u),'active':u.is_active} for u in User.objects.filter(profile__is_demo=True)]})

@api
@require_POST
def upload_image(request,pk):
    e=encounter_for(request.user,pk);require_role(request.user,'nurse','charge')
    f=request.FILES.get('image')
    if not f or f.size>5*1024*1024: raise WorkflowError('Choose a PNG or JPEG image smaller than 5 MB.')
    if request.POST.get('synthetic')!='true': raise WorkflowError('Confirm that the image is synthetic.')
    try:
        im=Image.open(f)
        if im.format not in ['PNG','JPEG'] or im.width*im.height>16000000: raise ValueError()
        im.verify();f.seek(0);im=Image.open(f).convert('RGB');im.thumbnail((1600,1600))
        output=io.BytesIO();im.save(output,format='JPEG')
    except Exception: raise WorkflowError('Invalid image. Use a valid PNG or JPEG, up to 16 megapixels.')
    with transaction.atomic():
        record=ClinicalImage(encounter=e,author=request.user,description=text_required(request.POST,'description',200))
        record.image.save(uuid.uuid4().hex+'.jpg',ContentFile(output.getvalue()),save=True)
        audit(request.user,'image_uploaded',e,record)
    return JsonResponse({'ok':True,'message':'Synthetic image saved.'})

@api
def image_file(request,pk):
    record=ClinicalImage.objects.get(pk=pk);encounter_for(request.user,record.encounter_id)
    response=FileResponse(record.image.open('rb'),content_type='image/jpeg')
    response['Cache-Control']='private, no-store'
    return response

@api
def barcode_image(request,pk,kind,record=0):
    import qrcode
    e=encounter_for(request.user,pk)
    if kind=='patient': value=e.patient.barcode
    elif kind=='specimen': value=e.labs.get(pk=record).label
    elif kind=='medication': value=e.medication_orders.get(pk=record).medication.barcode
    else: raise WorkflowError('Unknown barcode type.',404)
    output=io.BytesIO();qrcode.make(value).save(output,format='PNG')
    response=HttpResponse(output.getvalue(),content_type='image/png')
    response['Cache-Control']='private, no-store'
    return response

import uuid
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

USER = settings.AUTH_USER_MODEL
ROLES = [('nurse', 'Registered Nurse'), ('assistant', 'Patient Care Technician'), ('charge', 'Charge Nurse'), ('phlebotomist', 'Phlebotomist'), ('physician', 'Physician'), ('admin', 'Administrator')]

class Unit(models.Model):
    name = models.CharField(max_length=80, unique=True)
    def __str__(self): return self.name

class Profile(models.Model):
    user = models.OneToOneField(USER, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLES)
    unit = models.ForeignKey(Unit, null=True, on_delete=models.SET_NULL)
    availability = models.CharField(max_length=30, default='Available')
    is_demo = models.BooleanField(default=False)

class Patient(models.Model):
    mrn = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=100)
    dob = models.DateField()
    sex = models.CharField(max_length=20)
    history = models.TextField(blank=True)
    surgical_history = models.TextField(blank=True)
    is_demo = models.BooleanField(default=True)
    @property
    def barcode(self): return 'PAT-' + self.mrn
    @property
    def age(self):
        today = timezone.localdate()
        return today.year-self.dob.year-((today.month,today.day)<(self.dob.month,self.dob.day))

class Encounter(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='encounters')
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT)
    room = models.CharField(max_length=12)
    bed = models.CharField(max_length=8, default='A')
    diagnosis = models.CharField(max_length=200)
    complaint = models.TextField()
    problems = models.JSONField(default=list)
    attending = models.ForeignKey(USER, on_delete=models.PROTECT, related_name='attending_encounters')
    nurse = models.ForeignKey(USER, on_delete=models.PROTECT, null=True, related_name='nursing_encounters')
    care_team = models.ManyToManyField(USER, related_name='care_encounters')
    admitted_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, default='Admitted')
    code_status = models.CharField(max_length=40, default='Full code')
    warnings = models.JSONField(default=list)

class Allergy(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='allergies')
    substance = models.CharField(max_length=80)
    reaction = models.CharField(max_length=150)
    severity = models.CharField(max_length=30, default='High')

class Medication(models.Model):
    name = models.CharField(max_length=100)
    generic_name = models.CharField(max_length=100, blank=True)
    barcode = models.CharField(max_length=80, unique=True)
    allergen = models.CharField(max_length=80, blank=True)
    unit = models.CharField(max_length=20, default='mg')
    route = models.CharField(max_length=30, default='PO')

class MedicationOrder(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='medication_orders')
    medication = models.ForeignKey(Medication, on_delete=models.PROTECT)
    dose = models.DecimalField(max_digits=9, decimal_places=2)
    route = models.CharField(max_length=30)
    frequency = models.CharField(max_length=60)
    prn = models.BooleanField(default=False)
    indication = models.CharField(max_length=150, blank=True)
    requires_assessment = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[(s,s) for s in ['Active','Discontinued','Cancelled']], default='Active')
    starts_at = models.DateTimeField(default=timezone.now)
    ends_at = models.DateTimeField()
    prescriber = models.ForeignKey(USER, on_delete=models.PROTECT)

    @property
    def availability(self):
        """Current order eligibility, without altering the stored order/history."""
        if self.status != 'Active': return self.status
        now = timezone.now()
        if self.ends_at < now: return 'Expired'
        if self.starts_at > now: return 'Not started'
        return 'Active'

class MedicationSchedule(models.Model):
    order = models.ForeignKey(MedicationOrder, on_delete=models.CASCADE, related_name='schedules')
    due_at = models.DateTimeField()
    status = models.CharField(max_length=20, default='Scheduled', choices=[(s,s) for s in ['Scheduled','Administered','Held','Refused','Not Given','Cancelled']])

    @property
    def is_open(self):
        return self.status == 'Scheduled' and self.order.availability == 'Active'

    @property
    def display_status(self):
        if self.status != 'Scheduled': return self.status
        if self.order.availability != 'Active': return self.order.availability
        delta = (self.due_at - timezone.now()).total_seconds()
        return 'Overdue' if delta < -3600 else 'Due' if delta <= 0 else 'Scheduled'
    class Meta:
        constraints = [models.UniqueConstraint(fields=['order','due_at'], name='unique_med_occurrence')]

class Verification(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    schedule = models.ForeignKey(MedicationSchedule, on_delete=models.CASCADE)
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    created_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField()
    used = models.BooleanField(default=False)
    patient_barcode = models.CharField(max_length=80)
    medication_barcode = models.CharField(max_length=80)

class MedicationAdministration(models.Model):
    schedule = models.OneToOneField(MedicationSchedule, on_delete=models.CASCADE, related_name='administration')
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    actual_dose = models.DecimalField(max_digits=9, decimal_places=2)
    route = models.CharField(max_length=30)
    status = models.CharField(max_length=20)
    verification_method = models.CharField(max_length=40, default='Synthetic barcode')
    assessment = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    reason = models.TextField(blank=True)
    administered_at = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)

TASK_STATES = ['Scheduled','Due Soon','Due','Overdue','In Progress','Completed','Deferred','Cancelled']
class Task(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=180)
    category = models.CharField(max_length=30)
    due_at = models.DateTimeField()
    priority = models.CharField(max_length=20, default='Routine')
    status = models.CharField(max_length=20, choices=[(s,s) for s in TASK_STATES], default='Scheduled')
    schedule = models.OneToOneField(MedicationSchedule, null=True, blank=True, on_delete=models.CASCADE)
    source_key = models.CharField(max_length=100, unique=True, null=True, blank=True)
    class Meta:
        indexes = [models.Index(fields=['encounter','status','due_at'])]
    @property
    def display_status(self):
        if self.status not in ['Completed','Cancelled'] and self.schedule_id:
            availability = self.schedule.order.availability
            if availability != 'Active': return availability
        if self.status != 'Scheduled': return self.status
        delta = (self.due_at-timezone.now()).total_seconds()
        return 'Overdue' if delta < -3600 else 'Due' if delta <= 0 else 'Due Soon' if delta < 3600 else 'Scheduled'

    @property
    def is_open(self):
        return self.status not in ['Completed','Cancelled'] and (not self.schedule_id or self.schedule.is_open)

class TaskHistory(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='history')
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    status = models.CharField(max_length=20)
    reason = models.TextField(blank=True)
    at = models.DateTimeField(default=timezone.now)

class VitalObservation(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='vitals')
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    measured_at = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    values = models.JSONField()
    notes = models.TextField(blank=True)
    correction_of = models.OneToOneField('self', null=True, blank=True, on_delete=models.PROTECT, related_name='correction')
    correction_reason = models.TextField(blank=True)

class Flowsheet(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='flowsheets')
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    category = models.CharField(max_length=40)
    findings = models.JSONField()
    at = models.DateTimeField(default=timezone.now)

class IntakeOutput(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='io_entries')
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    direction = models.CharField(max_length=10, choices=[('Intake','Intake'),('Output','Output')])
    kind = models.CharField(max_length=40)
    volume_ml = models.PositiveIntegerField()
    at = models.DateTimeField(default=timezone.now)

LAB_STATES = ['Ordered','Awaiting Collection','Collection In Progress','Collected','In Transit','Received','Rejected','Resulted','Cancelled']
class LaboratoryOrder(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='labs')
    test = models.CharField(max_length=100)
    specimen_type = models.CharField(max_length=30)
    priority = models.CharField(max_length=20, default='Routine')
    instructions = models.TextField()
    prescriber = models.ForeignKey(USER, on_delete=models.PROTECT)
    status = models.CharField(max_length=30, choices=[(s,s) for s in LAB_STATES], default='Awaiting Collection')
    label = models.CharField(max_length=80, unique=True)
    result = models.CharField(max_length=150, blank=True)
    task = models.OneToOneField(Task, on_delete=models.CASCADE, null=True)
    created_at = models.DateTimeField(default=timezone.now)

class SpecimenCollection(models.Model):
    order = models.OneToOneField(LaboratoryOrder, on_delete=models.CASCADE, related_name='collection')
    collector = models.ForeignKey(USER, on_delete=models.PROTECT)
    collected_at = models.DateTimeField(default=timezone.now)
    site = models.CharField(max_length=100)
    notes = models.TextField(blank=True)
    patient_barcode = models.CharField(max_length=80)
    label_barcode = models.CharField(max_length=80)

class Note(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='notes')
    author = models.ForeignKey(USER, on_delete=models.PROTECT)
    kind = models.CharField(max_length=30, default='Nursing')
    content = models.TextField()
    status = models.CharField(max_length=20, default='Draft')
    at = models.DateTimeField(default=timezone.now)
    signed_at = models.DateTimeField(null=True)
    addendum_to = models.ForeignKey('self', null=True, blank=True, on_delete=models.PROTECT, related_name='addenda')

class NoteRevision(models.Model):
    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name='revisions')
    content = models.TextField()
    actor = models.ForeignKey(USER, on_delete=models.PROTECT)
    at = models.DateTimeField(default=timezone.now)

class Handoff(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='handoffs')
    author = models.ForeignKey(USER, on_delete=models.PROTECT, related_name='outgoing_handoffs')
    recipient = models.ForeignKey(USER, on_delete=models.PROTECT, related_name='incoming_handoffs')
    situation = models.TextField()
    background = models.TextField()
    assessment = models.TextField()
    recommendation = models.TextField()
    at = models.DateTimeField(default=timezone.now)
    acknowledged_at = models.DateTimeField(null=True)

class LineDrainAirway(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='ldas')
    kind = models.CharField(max_length=60)
    location = models.CharField(max_length=100)
    placed_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, default='Active')
    assessment = models.TextField()
    removed_at = models.DateTimeField(null=True)

class DeviceEvent(models.Model):
    device = models.ForeignKey(LineDrainAirway, on_delete=models.CASCADE, related_name='events')
    actor = models.ForeignKey(USER, null=True, on_delete=models.PROTECT)
    action = models.CharField(max_length=30)
    assessment = models.TextField()
    status = models.CharField(max_length=20)
    at = models.DateTimeField(default=timezone.now)

class ClinicalImage(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='images')
    author = models.ForeignKey(USER, on_delete=models.PROTECT)
    image = models.ImageField(upload_to='synthetic/')
    description = models.CharField(max_length=200)
    at = models.DateTimeField(default=timezone.now)

class Conversation(models.Model):
    title = models.CharField(max_length=120)
    is_demo = models.BooleanField(default=False)
    encounter = models.ForeignKey(Encounter, null=True, blank=True, on_delete=models.CASCADE)
    participants = models.ManyToManyField(USER)

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(USER, on_delete=models.PROTECT)
    content = models.TextField()
    at = models.DateTimeField(default=timezone.now)
    read_by = models.ManyToManyField(USER, related_name='read_messages')

class Notification(models.Model):
    recipient = models.ForeignKey(USER, on_delete=models.CASCADE)
    encounter = models.ForeignKey(Encounter, null=True, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    kind = models.CharField(max_length=30)
    priority = models.CharField(max_length=20, default='Routine')
    route = models.CharField(max_length=150)
    event_key = models.CharField(max_length=150, unique=True)
    at = models.DateTimeField(default=timezone.now)
    read_at = models.DateTimeField(null=True)

class BloodOrder(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='blood_orders')
    product = models.CharField(max_length=80)
    barcode = models.CharField(max_length=80, unique=True)
    compatible = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default='Ordered')
    first_verifier = models.ForeignKey(USER, null=True, on_delete=models.PROTECT, related_name='+')
    second_verifier = models.ForeignKey(USER, null=True, on_delete=models.PROTECT, related_name='+')
    started_at = models.DateTimeField(null=True)
    completed_at = models.DateTimeField(null=True)
    reaction = models.TextField(blank=True)

class OperationalRequest(models.Model):
    encounter = models.ForeignKey(Encounter, on_delete=models.CASCADE, related_name='operations')
    kind = models.CharField(max_length=20)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    priority = models.CharField(max_length=20, default='Routine')
    status = models.CharField(max_length=20, default='Requested')
    assigned = models.ForeignKey(USER, null=True, on_delete=models.PROTECT)
    at = models.DateTimeField(default=timezone.now)
    pickup_at = models.DateTimeField(null=True)
    completed_at = models.DateTimeField(null=True)

class AuditQuerySet(models.QuerySet):
    def update(self, **kwargs): raise ValidationError('Audit events are append-only.')
    def delete(self): raise ValidationError('Audit events cannot be deleted through the application.')

class AuditEvent(models.Model):
    actor = models.ForeignKey(USER, null=True, on_delete=models.PROTECT)
    role = models.CharField(max_length=20)
    action = models.CharField(max_length=60)
    encounter_id_snapshot = models.PositiveBigIntegerField(null=True)
    target_type = models.CharField(max_length=60)
    target_id = models.CharField(max_length=80)
    outcome = models.CharField(max_length=30, default='Success')
    metadata = models.JSONField(default=dict)
    correlation = models.UUIDField(default=uuid.uuid4)
    at = models.DateTimeField(default=timezone.now, db_index=True)
    objects = AuditQuerySet.as_manager()
    def save(self, *args, **kwargs):
        if self.pk: raise ValidationError('Audit events are append-only.')
        super().save(*args, **kwargs)
    def delete(self, *args, **kwargs): raise ValidationError('Audit events are append-only.')

class LoginAttempt(models.Model):
    key = models.CharField(max_length=64, unique=True)
    failures = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(default=timezone.now)

class MutationReceipt(models.Model):
    key = models.UUIDField()
    actor = models.ForeignKey(USER, on_delete=models.CASCADE)
    fingerprint = models.CharField(max_length=64)
    response = models.JSONField()
    created_at = models.DateTimeField(default=timezone.now)
    class Meta:
        constraints = [models.UniqueConstraint(fields=['key','actor'],name='unique_user_mutation')]

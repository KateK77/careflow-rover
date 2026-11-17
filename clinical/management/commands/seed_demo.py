from django.core.management.base import BaseCommand, CommandError
from clinical.seed import seed_demo

class Command(BaseCommand):
    help='Create demo data idempotently. For resets, sign in as admin and use the confirmation screen.'
    def handle(self,*args,**options):
        try: result=seed_demo()
        except Exception as exc: raise CommandError(str(exc))
        self.stdout.write(self.style.SUCCESS(result['message']))

import json
import time
from pathlib import Path
from django.test.runner import DiscoverRunner
from django.utils import timezone

class ReportRunner(DiscoverRunner):
    def run_suite(self,suite,**kwargs):
        started=time.perf_counter()
        result=super().run_suite(suite,**kwargs)
        payload={'executed_at':timezone.localtime().isoformat(),'tests':result.testsRun,'passed':result.testsRun-len(result.failures)-len(result.errors)-len(result.skipped),'failed':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'duration_seconds':round(time.perf_counter()-started,3),'failure_diagnostics':[{'test':str(t),'traceback':reason} for t,reason in result.failures+result.errors],'skipped_details':[{'test':str(t),'reason':reason} for t,reason in result.skipped]}
        path=Path(__file__).resolve().parents[1]/'docs'/'test-results-v2.json'
        path.parent.mkdir(exist_ok=True);path.write_text(json.dumps(payload,indent=2),encoding='utf-8')
        return result

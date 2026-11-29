"""Validate reused rewrites and record three current fixed-list measurements."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,importlib.metadata,json,platform,re,subprocess,sys,time,tomllib,xml.etree.ElementTree as ET
root=Path.cwd()
out=root/'reports/new-round'
marker=out/'measurement.json'

def now():return datetime.now(timezone.utc).isoformat()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def write(data):marker.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def call(command,log):
 started=time.perf_counter()
 p=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace')
 text=p.stdout+p.stderr
 (out/log).write_text(text,encoding='utf-8')
 print(text,flush=True)
 return p.returncode,time.perf_counter()-started,text
state={}
if (out/'confirmed-review.json').is_file():state=json.loads((out/'confirmed-review.json').read_text(encoding='utf-8'))
elif (out/'review-state.json').is_file():state=json.loads((out/'review-state.json').read_text(encoding='utf-8'))
review_rows=state.get('records',[])
confirmed=sum(r.get('verdict') in ('accepted','rejected') and bool(r.get('reason')) and bool(r.get('criterion')) for r in review_rows)
data={'status':'running','started_at':now(),'environment':{'python':platform.python_version(),'platform':platform.platform(),'packages':{}},
 'environment_kind':'participant native Docker','mutants_sha256':sha(root/'mutants.toml'),'source_head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
 'review_confirmed_count_at_measurement':confirmed,'review_status_at_measurement':state.get('status','not_recorded'),
 'review_order_disclosure':('The current review was confirmed before these technical mutation measurements.' if confirmed==23 else 'Technical mutation measurements occurred before final participant confirmation of all 23 current review records; later review is not blind to these scores.'),
 'mutation_reports':{},'mutation_runs':{},'rewritten_validation':{},'model_calls':0,'human_minutes_assigned_by_measurement':None,
 'combined_set_definition':'The unchanged official all set contains tests/manual and tests/generated only. Reused rewrites are validated separately.'}
for package in ('pytest','pytest-cov','coverage'):
 try:data['environment']['packages'][package]=importlib.metadata.version(package)
 except importlib.metadata.PackageNotFoundError:data['environment']['packages'][package]=None
write(data)
try:
 command=[sys.executable,'-m','pytest','tests/rewritten/test_fx_rewritten.py','-q','-p','no:cacheprovider','--junitxml=reports/new-round/reused-original.xml']
 code,seconds,log=call(command,'reused-original.log')
 xml=out/'reused-original.xml'
 cases=list(ET.parse(xml).getroot().iter('testcase')) if xml.is_file() else []
 data['rewritten_validation']={'command':command,'exit_code':code,'elapsed_seconds':seconds,'cases':len(cases),'failed_or_skipped':any(c.find(t)is not None for c in cases for t in ('failure','error','skipped'))}
 write(data)
 if code or len(cases)!=8 or data['rewritten_validation']['failed_or_skipped']:raise ValueError('Reused rewritten suite is not eight green original cases.')
 mutants=tomllib.loads((root/'mutants.toml').read_text(encoding='utf-8'))['mutant']
 ids=sorted(m['id'] for m in mutants)
 counts={}
 for m in mutants:counts[m['class']]=counts.get(m['class'],0)+1
 if len(ids)!=12 or len(set(ids))!=12 or len(counts)!=4 or set(counts.values())!={3}:raise ValueError('Expected fixed twelve mutants, three per class.')
 for suite in ('manual','generated','all'):
  command=[sys.executable,'tools/run_mutants.py','--set',suite]
  code,seconds,log=call(command,'mutants-'+suite+'.log')
  found=re.search(r'\u0417\u0432\u0456\u0442: (reports/mutants-[^\s]+\.json)',log)
  data['mutation_runs'][suite]={'command':command,'exit_code':code,'elapsed_seconds':seconds}
  if code or not found:raise ValueError('Mutation measurement did not finish: '+suite)
  name=found.group(1)
  report=json.loads((root/name).read_text(encoding='utf-8'))
  if report.get('set')!=suite or report.get('total')!=12 or sorted(r['id']for r in report.get('rows',[]))!=ids:raise ValueError('Measured mutant ids differ: '+suite)
  if report.get('mutants_git',{}).get('uncommitted') is not False or not report['mutants_git'].get('commit'):raise ValueError('Mutant list is not committed: '+suite)
  if set(report.get('by_class',{}))!=set(counts) or any(v.get('total')!=3 for v in report['by_class'].values()):raise ValueError('Measured classes differ: '+suite)
  if sha(root/'mutants.toml')!=data['mutants_sha256']:raise ValueError('Mutant list changed during measurement.')
  data['mutation_reports'][suite]=name
  write(data)
 data.update(status='completed',finished_at=now())
 write(data)
except Exception as exc:
 data.update(status='failed',finished_at=now(),error=type(exc).__name__+': '+str(exc))
 write(data)
 raise

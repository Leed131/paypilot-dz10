"""Two original-suite checks, separate subprocesses, one Docker environment."""
from pathlib import Path
from datetime import datetime,timezone
import importlib.metadata,json,platform,subprocess,sys,time
out=Path("reports/new-round")
result={"started_at":datetime.now(timezone.utc).isoformat(),"python":platform.python_version(),
 "platform":platform.platform(),"packages":{},"suites":{}}
for name in ("pytest","pytest-cov","coverage"):
 try:result["packages"][name]=importlib.metadata.version(name)
 except importlib.metadata.PackageNotFoundError:result["packages"][name]=None
for name in ("manual","generated"):
 command=[sys.executable,"-m","pytest","tests/"+name,"-q","-p","no:cacheprovider",
  "--cov=app.engines.fx","--cov-report=term-missing",
  "--cov-report=json:reports/new-round/"+name+"-coverage.json",
  "--junitxml=reports/new-round/"+name+"-original.xml"]
 started=time.perf_counter()
 proc=subprocess.run(command,capture_output=True,text=True,encoding="utf-8",errors="replace")
 log=proc.stdout+proc.stderr
 (out/(name+"-original.log")).write_text(log,encoding="utf-8")
 result["suites"][name]={"command":command,"exit_code":proc.returncode,"elapsed_seconds":time.perf_counter()-started}
 print("=== "+name+" ===",flush=True)
 print(log,flush=True)
result["finished_at"]=datetime.now(timezone.utc).isoformat()
(out/"original-check-container.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
sys.exit(0 if all(v["exit_code"]==0 for v in result["suites"].values()) else 1)

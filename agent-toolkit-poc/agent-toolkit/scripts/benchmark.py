"""Prepare disposable cases and score with pristine checks; run only trusted code in isolation."""
import argparse,pathlib,shutil,subprocess,tempfile,os
ROOT=pathlib.Path(__file__).resolve().parents[1]/'benchmarks/fixtures'
CASES={'bash-quoting':(['list.sh'],['check.sh'],['bash','check.sh']),'python-regression':(['app.py'],['test_app.py'],['python3','-m','unittest','test_app']),'go-reconcile':(['go.mod','reconcile.go'],['reconcile_test.go'],['go','test','./...']),'k8s-selector':(['resources.json'],['check.py'],['python3','check.py'])}
p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','score']);p.add_argument('case',choices=CASES);p.add_argument('workspace',type=pathlib.Path);a=p.parse_args();src=ROOT/a.case; files,checks,cmd=CASES[a.case]
if a.action=='prepare':
 a.workspace.mkdir(parents=True,exist_ok=False)
 for f in files+['task.md']: shutil.copyfile(src/f,a.workspace/f)
else:
 with tempfile.TemporaryDirectory() as d:
  dest=pathlib.Path(d)
  for f in files:
   q=a.workspace/f
   if q.is_symlink() or not q.is_file(): raise SystemExit(f'Invalid submission: {f}')
   shutil.copyfile(q,dest/f)
  for f in checks: shutil.copyfile(src/f,dest/f)
  env={k:os.environ[k] for k in ('PATH','LANG','LC_ALL') if k in os.environ}; env.update(HOME=d,GOCACHE=str(dest/'.gocache'),GOMODCACHE=str(dest/'.gomodcache'));env.update(GOPROXY='off',GOSUMDB='off',GOTOOLCHAIN='local')
  raise SystemExit(subprocess.run(cmd,cwd=dest,env=env,timeout=120).returncode)

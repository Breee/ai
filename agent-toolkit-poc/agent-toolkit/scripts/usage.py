"""Aggregate actual reported usage; never mix billing units or omit failed runs."""
import argparse,json,math
from collections import defaultdict
def summarize(rows):
    groups=defaultdict(list); seen=set()
    for x in rows:
        key=tuple(x[k] for k in ('harness','model','variant','billing_unit','suite'))
        if any(not isinstance(k,str) or not k.strip() for k in key): raise ValueError('Invalid group')
        ident=x['run_id']
        if not isinstance(ident,str) or not ident.strip(): raise ValueError('Invalid run_id')
        if ident in seen: raise ValueError('Duplicate run')
        seen.add(ident)
        if type(x['pass']) is not bool: raise ValueError('pass must be boolean')
        for k in ('input_uncached','input_cached','output','cost','seconds'):
            v=x[k]
            if v is None and k != 'seconds': continue
            if type(v) not in (int,float) or not math.isfinite(v) or v<0: raise ValueError(f'Invalid {k}')
        groups[key].append(x)
    for key,rs in sorted(groups.items()):
        n=sum(r['pass'] for r in rs); cost=sum(r['cost'] for r in rs) if all(r['cost'] is not None for r in rs) else None
        yield dict(zip(('harness','model','variant','billing_unit','suite'),key)) | dict(runs=len(rs),passed=n,success_rate=n/len(rs),missing_cost_runs=sum(r['cost'] is None for r in rs),cost_per_success=cost/n if n and cost is not None else None) | {k:(sum(r[k] for r in rs) if all(r[k] is not None for r in rs) else None) for k in ('input_uncached','input_cached','output','cost','seconds')}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file');a=p.parse_args()
    with open(a.file) as f:
        for r in summarize(json.loads(l) for l in f if l.strip()): print(json.dumps(r))

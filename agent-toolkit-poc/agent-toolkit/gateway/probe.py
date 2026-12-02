"""Synthetic, content-free telemetry; never persist response text or credentials."""
import argparse,json,os,time,urllib.request,uuid

def usage_fields(usage):
    details=usage.get('prompt_tokens_details') or {}
    total=usage.get('prompt_tokens'); cached=details.get('cached_tokens',usage.get('cache_read_input_tokens'))
    write=details.get('cache_write_tokens',usage.get('cache_creation_input_tokens'))
    # OpenAI normalized usage includes cached tokens in prompt_tokens. Do not infer missing data.
    fresh=total-cached-write if all(isinstance(v,int) for v in (total,cached,write)) and total>=cached+write else None
    return {'input_total':total,'input_cached':cached,'input_cache_write':write,'input_uncached':fresh,'output':usage.get('completion_tokens')}
def request(model,messages,session):
    key=os.environ['LITELLM_API_KEY']; url='http://127.0.0.1:4000/v1/chat/completions'
    body={'model':model,'messages':messages,'metadata':{'session_id':session},'max_tokens':64,'stream':False}
    req=urllib.request.Request(url,json.dumps(body).encode(),{'Authorization':'Bearer '+key,'Content-Type':'application/json'})
    start=time.monotonic()
    with urllib.request.urlopen(req,timeout=120) as r:
        data=json.load(r); headers=r.headers
    return {'alias':model,'reported_model':data.get('model'),'request_id':data.get('id'),'seconds':time.monotonic()-start,'reported_cost':headers.get('x-litellm-response-cost'),**usage_fields(data.get('usage') or {})}
def main():
    p=argparse.ArgumentParser();p.add_argument('--model',choices=['economy','balanced','expert','auto'],default='economy');p.add_argument('--calls',type=int,default=3);p.add_argument('--prefix-lines',type=int,default=400);a=p.parse_args()
    if not 2<=a.calls<=10 or not 1<=a.prefix_lines<=1000:p.error('Bound calls and prefix size')
    session=str(uuid.uuid4()); prefix='Synthetic run '+session+'\n'+'\n'.join(f'Synthetic service {i}: healthy, replicas 3, region test.' for i in range(a.prefix_lines))
    for i in range(a.calls):
        print(json.dumps({'session':session,'call':i+1,**request(a.model,[{'role':'system','content':prefix},{'role':'user','content':f'Reply OK. Probe {i}.'}],session)}),flush=True)
if __name__=='__main__':main()

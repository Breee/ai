"""Generate config without installing a router or silently choosing models."""
import argparse,json,pathlib,os,tempfile
ALIASES=('economy','balanced','expert')
def build(models, auto=False):
    if set(models)!=set(ALIASES): raise ValueError('Exactly economy, balanced, expert required')
    for params in models.values():
        if not isinstance(params,dict) or not params.get('model') or 'REPLACE' in params['model']: raise ValueError('Choose verified upstream model IDs')
        for key,value in params.items():
            if key not in {'model','api_key','api_base','litellm_credential_name','api_version','rpm','tpm','max_tokens','max_input_tokens','max_output_tokens'}: raise ValueError(f'Unsupported deployment field: {key}')
            if key == 'api_key' and (not isinstance(value,str) or not value.startswith('os.environ/')): raise ValueError('Use environment reference for API keys')
    entries=[{'model_name':a,'litellm_params':models[a]} for a in ALIASES]
    if auto:
        entries.append({'model_name':'auto','litellm_params':{'model':'auto_router/complexity_router','complexity_router_config':{'classifier_type':'heuristic','session_affinity':True,'session_affinity_ttl_seconds':3600,'tiers':{'SIMPLE':'economy','MEDIUM':'economy','COMPLEX':'balanced','REASONING':'expert'}},'complexity_router_default_model':'balanced'}})
    return {'model_list':entries,'router_settings':{'optional_pre_call_checks':['deployment_affinity','session_affinity','prompt_caching'],'deployment_affinity_ttl_seconds':3600,'num_retries':0},'litellm_settings':{'cache':False,'set_verbose':False},'general_settings':{'master_key':'os.environ/LITELLM_MASTER_KEY','store_prompts_in_spend_logs':False}}
def main():
    p=argparse.ArgumentParser();p.add_argument('models',type=pathlib.Path);p.add_argument('--auto',action='store_true');p.add_argument('--output',type=pathlib.Path,default=pathlib.Path(__file__).with_name('config.yaml'));a=p.parse_args()
    result=build(json.loads(a.models.read_text()),a.auto)
    # JSON is a YAML subset; use .yaml if required by installed proxy.
    if a.output.is_symlink(): raise ValueError('Refusing symlink output')
    with tempfile.NamedTemporaryFile(mode='w',dir=a.output.parent,delete=False) as f:
        tmp=f.name; json.dump(result,f,indent=2); f.write('\n')
    try: os.replace(tmp,a.output)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
if __name__=='__main__':main()

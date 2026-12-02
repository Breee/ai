import importlib.util, pathlib, unittest
root=pathlib.Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/'gateway'/f'{name}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
render=load('render');probe=load('probe')
class Gateway(unittest.TestCase):
    def setUp(self): self.models={a:{'model':'github_copilot/test-'+a} for a in render.ALIASES}
    def test_explicit(self):
        c=render.build(self.models);self.assertEqual(len(c['model_list']),3);self.assertFalse(c['litellm_settings']['cache'])
    def test_auto(self):
        c=render.build(self.models,True);p=c['model_list'][-1]['litellm_params'];self.assertEqual(p['complexity_router_default_model'],'balanced');self.assertTrue(p['complexity_router_config']['session_affinity'])
    def test_placeholder(self):
        self.models['economy']['model']='github_copilot/REPLACE';self.assertRaises(ValueError,render.build,self.models)
    def test_secret(self):
        self.models['economy']['api_key']='secret';self.assertRaises(ValueError,render.build,self.models)
    def test_missing_usage(self): self.assertIsNone(probe.usage_fields({'prompt_tokens':100})['input_cached'])
    def test_usage(self): self.assertEqual(probe.usage_fields({'prompt_tokens':100,'prompt_tokens_details':{'cached_tokens':70,'cache_write_tokens':10}})['input_uncached'],20)
    def test_unknown_deployment_field(self):
        self.models['economy']['token']='secret';self.assertRaises(ValueError,render.build,self.models)

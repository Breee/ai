import importlib.util, pathlib, unittest
root=pathlib.Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/'gateway'/f'{name}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
probe=load('probe')
class Gateway(unittest.TestCase):
    def test_missing_usage(self): self.assertIsNone(probe.usage_fields({'prompt_tokens':100})['input_cached'])
    def test_usage(self): self.assertEqual(probe.usage_fields({'prompt_tokens':100,'prompt_tokens_details':{'cached_tokens':70,'cache_write_tokens':10}})['input_uncached'],20)

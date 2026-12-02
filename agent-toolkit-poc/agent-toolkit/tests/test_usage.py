import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from usage import summarize
class Usage(unittest.TestCase):
 def row(self,**kw): return dict(harness='h',model='m',variant='v',billing_unit='USD',suite='s',run_id='1',**{'pass':True},input_uncached=1,input_cached=0,output=1,cost=2,seconds=1)|kw
 def test_failure_cost(self): self.assertEqual(list(summarize([self.row(),self.row(run_id='2',**{'pass':False})]))[0]['cost_per_success'],4)
 def test_units(self): self.assertEqual(len(list(summarize([self.row(),self.row(billing_unit='credits',run_id='2')]))),2)
 def test_duplicate(self):
  with self.assertRaises(ValueError): list(summarize([self.row(),self.row()]))
 def test_missing_cost(self):
  r=list(summarize([self.row(),self.row(run_id='2',cost=None,**{'pass':False})]))[0]
  self.assertIsNone(r['cost_per_success']); self.assertEqual(r['runs'],2)
 def test_duplicate_across_groups(self):
  with self.assertRaises(ValueError): list(summarize([self.row(),self.row(variant='other')]))

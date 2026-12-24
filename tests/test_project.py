import unittest
from roc_threshold_sweep import solve
INPUT={'labels': [1, 0, 1, 0], 'scores': [0.9, 0.8, 0.4, 0.1], 'threshold': 0.5}
EXPECTED={'tp': 1, 'fp': 1, 'fn': 1, 'f1': 0.5}
class TestProject(unittest.TestCase):
 def test_reference_case(self):
  result=(lambda: solve(**INPUT))()
  if isinstance(EXPECTED,float): self.assertAlmostEqual(result,EXPECTED,places=5)
  elif isinstance(EXPECTED,tuple):
   for a,b in zip(result,EXPECTED): self.assertAlmostEqual(a,b,places=5)
  elif isinstance(EXPECTED,list) and EXPECTED and isinstance(EXPECTED[0],float):
   for a,b in zip(result,EXPECTED): self.assertAlmostEqual(a,b,places=5)
  else: self.assertEqual(result,EXPECTED)
 def test_bad_input(self):
  with self.assertRaises((TypeError,ValueError,KeyError,ZeroDivisionError)): solve()
if __name__=="__main__": unittest.main()

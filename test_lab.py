import unittest
from task1 import estimate_cost
from task3 import attention,positions
from task4 import validate
from golden import tickets,resumes,problems
from collections import Counter
import numpy as np

class LabTests(unittest.TestCase):
    def test_cost(self):
        self.assertEqual(estimate_cost(45_000_000,12_000_000,.25,2),35.25)
        self.assertEqual(estimate_cost(0,0,2,3),0)

    def test_attention(self):
        x=np.eye(4)
        w,y=attention(x,x,x)
        self.assertEqual(w.shape,(4,4))
        np.testing.assert_allclose(w.sum(axis=1),1)
        np.testing.assert_allclose(w,y)
        self.assertAlmostEqual(w[0,0],np.exp(.5)/(np.exp(.5)+3))

    def test_stability(self):
        x=np.full((4,4),10000.)
        w,_=attention(x,x,x)
        np.testing.assert_allclose(w,.25)

    def test_positions(self):
        pe=positions()
        self.assertEqual(pe.shape,(10,8))
        np.testing.assert_allclose(pe[0],[0,1]*4)
        np.testing.assert_allclose(pe[:,::2]**2+pe[:,1::2]**2,1)

    def test_data(self):
        self.assertEqual(len(set(t[0] for t in tickets)),15)
        self.assertEqual(Counter(t[1] for t in tickets),dict(Account=5,Billing=5,Technical=5))
        self.assertEqual(len(resumes),5)
        self.assertEqual([x[1] for x in problems],[6*8-13,(720-120)/3,60*2.5+35,900*.8+30,80*.75+12])

    def test_schema(self):
        self.assertEqual(validate("oops")[0],"invalid JSON")
        self.assertEqual(validate('{}')[0],"invalid schema")
        self.assertEqual(validate('{"name":"A","skills":[],"years_experience":"3"}')[0],"invalid schema")
        self.assertEqual(validate('{"name":"A","skills":[],"years_experience":3}')[0],"valid")

if __name__=="__main__":
    unittest.main()

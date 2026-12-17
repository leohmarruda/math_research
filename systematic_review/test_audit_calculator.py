import importlib.util
import unittest
from fractions import Fraction
from pathlib import Path
spec = importlib.util.spec_from_file_location('calc', Path(__file__).with_name('audit_calculator.py'))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

class Audit(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(c.upper_limit(3000,600,0),13)
        self.assertEqual(c.upper_limit(3000,600,1),21)
        self.assertEqual(c.plan(3000,120,'0.95')['min_n_if_x_zero_s_1'],1044)
        self.assertEqual(c.plan(3000,120,'0.98')['min_n_if_x_zero_s_1'],1895)
    def test_imperfect(self):
        try:
            import scipy
        except ImportError:
            self.skipTest('SciPy not available')
        self.assertEqual(c.upper_limit(3000,600,0,s='0.9'),15)
        self.assertEqual(c.upper_limit(3000,600,0,s='0.8'),17)
        self.assertGreater(c.upper_limit(10,10,0,s='0.1'),0)
    def test_extremes(self):
        self.assertEqual(c.upper_limit(0,0,0),0)
        self.assertEqual(c.upper_limit(10,0,0),10)
        self.assertEqual(c.upper_limit(10,10,3),3)
        self.assertEqual(c.upper_limit(10,5,0,s=0),10)
        self.assertIsNone(c.evaluate(0,0,0,0)['recall_pre_bound'])
        self.assertFalse(c.evaluate(0,0,0,0,R=1)['meets_pre'])
        self.assertTrue(c.evaluate(0,0,0,0,L=0)['meets_pre'])
    def test_boundary_and_recovery(self):
        self.assertEqual(c.upper_limit(20,19,0,alpha='0.05'),0)
        a=c.evaluate(10,10,2,8,R=1,L=0)
        self.assertFalse(a['meets_pre']); self.assertTrue(a['meets_post'])
    def test_invalid(self):
        for args in [(3,4,0),(3,1,2),(-1,0,0)]:
            with self.assertRaises(ValueError): c.upper_limit(*args)
        with self.assertRaises(ValueError): c.upper_limit(3,1,1,s=0)
        with self.assertRaises(ValueError): c.plan(10,0,'0.95')
    def test_budget(self):
        self.assertTrue(c.check_budget(['0.025','0.025'],'0.05'))
        self.assertFalse(c.check_budget(['0.03','0.03'],'0.05'))
    def test_inversion_and_small_exhaustive_coverage(self):
        # Exact check over all populations N<=10, alpha=1/5.
        a=Fraction(1,5)
        for N in range(11):
            for n in range(N+1):
                limits=[c.upper_limit(N,n,x,a) for x in range(n+1)]
                for x,mu in enumerate(limits):
                    expected=max(M for M in range(x,N+1) if c.exact_tail(N,M,n,x)>a)
                    self.assertEqual(mu,expected)
                for M in range(N+1):
                    failure=sum((c.exact_tail(N,M,n,x)-(c.exact_tail(N,M,n,x-1) if x else 0))
                                for x in range(n+1) if limits[x]<M)
                    self.assertLessEqual(failure,a)
    def test_minimum_planning(self):
        for N in range(1,16):
            for m in range(N):
                n=c.minimum_sample(N,m)
                self.assertLessEqual(c.upper_limit(N,n,0),m)
                if n: self.assertGreater(c.upper_limit(N,n-1,0),m)

if __name__ == '__main__': unittest.main()

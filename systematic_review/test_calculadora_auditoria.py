import importlib.util
import unittest
from fractions import Fraction
from pathlib import Path
spec = importlib.util.spec_from_file_location('calc', Path(__file__).with_name('calculadora-auditoria.py'))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

class Auditoria(unittest.TestCase):
    def test_exemplos(self):
        self.assertEqual(c.limite(3000,600,0),13)
        self.assertEqual(c.limite(3000,600,1),21)
        self.assertEqual(c.planejar(3000,120,'0.95')['n_minimo_se_x_zero_s_1'],1044)
        self.assertEqual(c.planejar(3000,120,'0.98')['n_minimo_se_x_zero_s_1'],1895)
    def test_imperfeita(self):
        try:
            import scipy
        except ImportError:
            self.skipTest('SciPy ausente')
        self.assertEqual(c.limite(3000,600,0,s='0.9'),15)
        self.assertEqual(c.limite(3000,600,0,s='0.8'),17)
        self.assertGreater(c.limite(10,10,0,s='0.1'),0)
    def test_extremos(self):
        self.assertEqual(c.limite(0,0,0),0)
        self.assertEqual(c.limite(10,0,0),10)
        self.assertEqual(c.limite(10,10,3),3)
        self.assertEqual(c.limite(10,5,0,s=0),10)
        self.assertIsNone(c.avaliar(0,0,0,0)['recall_pre_limite'])
        self.assertFalse(c.avaliar(0,0,0,0,R=1)['atende_pre'])
        self.assertTrue(c.avaliar(0,0,0,0,L=0)['atende_pre'])
    def test_fronteira_e_recuperacao(self):
        self.assertEqual(c.limite(20,19,0,alfa='0.05'),0)
        a=c.avaliar(10,10,2,8,R=1,L=0)
        self.assertFalse(a['atende_pre']); self.assertTrue(a['atende_pos'])
    def test_invalidos(self):
        for args in [(3,4,0),(3,1,2),(-1,0,0)]:
            with self.assertRaises(ValueError): c.limite(*args)
        with self.assertRaises(ValueError): c.limite(3,1,1,s=0)
        with self.assertRaises(ValueError): c.planejar(10,0,'0.95')
    def test_orcamento(self):
        self.assertTrue(c.checar_orcamento(['0.025','0.025'],'0.05'))
        self.assertFalse(c.checar_orcamento(['0.03','0.03'],'0.05'))
    def test_inversao_e_cobertura_exaustiva_pequena(self):
        # Verificação exata em todas as populações N<=10, alfa=1/5.
        a=Fraction(1,5)
        for N in range(11):
            for n in range(N+1):
                limites=[c.limite(N,n,x,a) for x in range(n+1)]
                for x,mu in enumerate(limites):
                    esperado=max(M for M in range(x,N+1) if c.cauda_exata(N,M,n,x)>a)
                    self.assertEqual(mu,esperado)
                for M in range(N+1):
                    falha=sum((c.cauda_exata(N,M,n,x)-(c.cauda_exata(N,M,n,x-1) if x else 0))
                              for x in range(n+1) if limites[x]<M)
                    self.assertLessEqual(falha,a)
    def test_planejamento_minimo(self):
        for N in range(1,16):
            for m in range(N):
                n=c.amostra_minima(N,m)
                self.assertLessEqual(c.limite(N,n,0),m)
                if n: self.assertGreater(c.limite(N,n-1,0),m)

if __name__ == '__main__': unittest.main()

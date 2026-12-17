#!/usr/bin/env python3
"""Limites finitos de auditoria, condicionais ao desenho e à referência."""
import argparse
import json
import math
from fractions import Fraction


def frac(v):
    return Fraction(str(v))


def inteiro(nome, v, minimo=0):
    if isinstance(v, bool) or not isinstance(v, int) or v < minimo:
        raise ValueError(f'{nome} deve ser inteiro >= {minimo}')


def parametros(N, n, x, alfa, s):
    for nome, v in [('N', N), ('n', n), ('x', x)]:
        inteiro(nome, v)
    a, d = frac(alfa), frac(s)
    if not 0 <= x <= n <= N or not 0 < a < 1 or not 0 <= d <= 1:
        raise ValueError('Exige 0 <= x <= n <= N, 0 < alfa < 1, 0 <= s <= 1')
    if d == 0 and x != 0:
        raise ValueError('x > 0 é incompatível com s=0 sem falsos positivos')
    return a, d


def cauda_exata(N, M, n, x):
    """Probabilidade hipergeométrica inferior como Fraction."""
    inteiro('M', M)
    parametros(N, n, x, '0.05', 1)
    if M > N:
        raise ValueError('M > N')
    lo, hi = max(0, n-(N-M)), min(M, n, x)
    if hi < lo:
        return Fraction(0)
    if x >= min(M, n):
        return Fraction(1)
    return Fraction(sum(math.comb(M, j)*math.comb(N-M, n-j)
                        for j in range(lo, hi+1)), math.comb(N, n))


def cauda_imperfeita(N, M, n, x, s):
    from scipy.stats import hypergeom, binom
    from scipy.special import logsumexp
    import numpy as np
    lo, hi = max(0, n-(N-M)), min(M, n)
    j = np.arange(lo, hi+1)
    logp = hypergeom.logpmf(j, N, M, n) + binom.logcdf(x, j, float(s))
    return float(np.exp(logsumexp(logp)))


def limite(N, n, x, alfa='0.05', s=1):
    a, d = parametros(N, n, x, alfa, s)
    if n == 0 or d == 0:
        return N
    if d == 1 and n == N:
        return x
    def aceita(M):
        if d == 1:
            return cauda_exata(N, M, n, x) > a
        p = cauda_imperfeita(N, M, n, x, d)
        if not math.isfinite(p):
            raise ArithmeticError('Cauda numérica inválida')
        if math.isclose(p, float(a), rel_tol=1e-9, abs_tol=1e-14):
            raise ArithmeticError('Cauda próxima de alfa: confirmar com maior precisão')
        return p > float(a)
    lo, hi = x, N
    while lo < hi:
        mid = (lo + hi + 1)//2
        if aceita(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def avaliar(N, n, x, K, R=None, L=None, alfa='0.05', s=1):
    inteiro('K', K)
    if L is not None:
        inteiro('L', L)
    r = None if R is None else frac(R)
    if r is not None and not 0 < r <= 1:
        raise ValueError('R deve estar em (0,1]')
    mu = limite(N, n, x, alfa, s)
    den = K+mu
    pre = Fraction(K, den) if den else None
    pos = Fraction(K+x, den) if den else None
    def atende(q, perda):
        if r is None and L is None:
            return None
        return (r is None or (q is not None and q >= r)) and (L is None or perda <= L)
    return {'M_U': mu, 'perda_pre_max': mu, 'perda_residual_max': mu-x,
            'recall_pre_limite': float(pre) if pre is not None else None,
            'recall_pos_limite': float(pos) if pos is not None else None,
            'atende_pre': atende(pre, mu), 'atende_pos': atende(pos, mu-x),
            'alfa': str(alfa), 's_assumido': str(s),
            'premissas': 'Amostra aleatória simples sem reposição; K completo e correto; referência perfeita ou detecções independentes com s comum, sem falsos positivos; pós exige recuperar x; unidade e etapa fixas. Não cobre perdas de busca.'}


def amostra_minima(N, m, alfa='0.05'):
    """Menor n para M_U <= m, se x=0 e s=1."""
    inteiro('N', N); inteiro('m', m)
    a, _ = parametros(N, 0, 0, alfa, 1)
    if m >= N:
        return 0
    lo, hi = 0, N
    while lo < hi:
        mid = (lo+hi)//2
        if cauda_exata(N, m+1, mid, 0) <= a:
            hi = mid
        else:
            lo = mid+1
    return lo


def planejar(N, K, R=None, L=None, alfa='0.05'):
    inteiro('N', N); inteiro('K', K)
    if R is None and L is None:
        raise ValueError('Informe R e/ou L')
    m = N
    if R is not None:
        r = frac(R)
        if not 0 < r <= 1:
            raise ValueError('R deve estar em (0,1]')
        if K == 0:
            raise ValueError('K=0: zero achados não demonstra recall positivo')
        m = min(m, math.floor(K*(1-r)/r))
    if L is not None:
        inteiro('L', L)
        m = min(m, L)
    return {'M_U_max': m, 'n_minimo_se_x_zero_s_1': amostra_minima(N, m, alfa),
            'K_cenario': K, 'N': N, 'alfa': str(alfa),
            'aviso': 'Cenário de zero achados e referência perfeita; não garante aprovação.'}


def checar_orcamento(alfas, global_alfa):
    a, valores = frac(global_alfa), [frac(i) for i in alfas]
    if not 0 < a < 1 or not valores or any(not 0 < i < 1 for i in valores):
        raise ValueError('Alfas devem estar em (0,1), família não vazia')
    return sum(valores) <= a


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    for nome in ('limite', 'planejar'):
        q = sub.add_parser(nome)
        for arg in ('N', 'K'):
            q.add_argument('--'+arg, type=int, required=True)
        q.add_argument('--R'); q.add_argument('--L', type=int)
        q.add_argument('--alfa', default='0.05')
        if nome == 'limite':
            q.add_argument('--n', type=int, required=True)
            q.add_argument('--x', type=int, required=True)
            q.add_argument('--s', default='1')
    q = sub.add_parser('orcamento'); q.add_argument('--global-alfa', required=True)
    q.add_argument('alfas', nargs='+')
    sub.add_parser('exemplo')
    a = p.parse_args()
    try:
        if a.cmd == 'limite':
            out = avaliar(a.N,a.n,a.x,a.K,a.R,a.L,a.alfa,a.s)
        elif a.cmd == 'planejar':
            out = planejar(a.N,a.K,a.R,a.L,a.alfa)
        elif a.cmd == 'orcamento':
            out = {'soma_dentro_do_orcamento': checar_orcamento(a.alfas,a.global_alfa)}
        else:
            out = {'cenarios': [dict(x=x, **avaliar(3000,600,x,120,'0.95',s=s))
                                 for x,s in [(0,1),(0,'0.9'),(0,'0.8'),(1,1)]],
                   'planejamento': [planejar(3000,120,r) for r in ['0.95','0.98']]}
        print(json.dumps(out, ensure_ascii=False, indent=2))
    except (ValueError, ArithmeticError, ImportError) as e:
        p.error(str(e))


if __name__ == '__main__':
    main()

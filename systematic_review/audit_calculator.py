#!/usr/bin/env python3
"""Finite audit bounds, conditional on the design and the reference standard."""
import argparse
import json
import math
from fractions import Fraction


def frac(v):
    return Fraction(str(v))


def check_int(name, v, minimum=0):
    if isinstance(v, bool) or not isinstance(v, int) or v < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')


def parameters(N, n, x, alpha, s):
    for name, v in [('N', N), ('n', n), ('x', x)]:
        check_int(name, v)
    a, d = frac(alpha), frac(s)
    if not 0 <= x <= n <= N or not 0 < a < 1 or not 0 <= d <= 1:
        raise ValueError('Requires 0 <= x <= n <= N, 0 < alpha < 1, 0 <= s <= 1')
    if d == 0 and x != 0:
        raise ValueError('x > 0 is incompatible with s=0 without false positives')
    return a, d


def exact_tail(N, M, n, x):
    """Lower hypergeometric probability as a Fraction."""
    check_int('M', M)
    parameters(N, n, x, '0.05', 1)
    if M > N:
        raise ValueError('M > N')
    lo, hi = max(0, n-(N-M)), min(M, n, x)
    if hi < lo:
        return Fraction(0)
    if x >= min(M, n):
        return Fraction(1)
    return Fraction(sum(math.comb(M, j)*math.comb(N-M, n-j)
                        for j in range(lo, hi+1)), math.comb(N, n))


def imperfect_tail(N, M, n, x, s):
    from scipy.stats import hypergeom, binom
    from scipy.special import logsumexp
    import numpy as np
    lo, hi = max(0, n-(N-M)), min(M, n)
    j = np.arange(lo, hi+1)
    logp = hypergeom.logpmf(j, N, M, n) + binom.logcdf(x, j, float(s))
    return float(np.exp(logsumexp(logp)))


def upper_limit(N, n, x, alpha='0.05', s=1):
    a, d = parameters(N, n, x, alpha, s)
    if n == 0 or d == 0:
        return N
    if d == 1 and n == N:
        return x
    def accepts(M):
        if d == 1:
            return exact_tail(N, M, n, x) > a
        p = imperfect_tail(N, M, n, x, d)
        if not math.isfinite(p):
            raise ArithmeticError('Invalid numerical tail')
        if math.isclose(p, float(a), rel_tol=1e-9, abs_tol=1e-14):
            raise ArithmeticError('Tail close to alpha: confirm with higher precision')
        return p > float(a)
    lo, hi = x, N
    while lo < hi:
        mid = (lo + hi + 1)//2
        if accepts(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def evaluate(N, n, x, K, R=None, L=None, alpha='0.05', s=1):
    check_int('K', K)
    if L is not None:
        check_int('L', L)
    r = None if R is None else frac(R)
    if r is not None and not 0 < r <= 1:
        raise ValueError('R must be in (0,1]')
    mu = upper_limit(N, n, x, alpha, s)
    den = K+mu
    pre = Fraction(K, den) if den else None
    post = Fraction(K+x, den) if den else None
    def meets(q, loss):
        if r is None and L is None:
            return None
        return (r is None or (q is not None and q >= r)) and (L is None or loss <= L)
    return {'M_U': mu, 'max_loss_pre': mu, 'max_residual_loss': mu-x,
            'recall_pre_bound': float(pre) if pre is not None else None,
            'recall_post_bound': float(post) if post is not None else None,
            'meets_pre': meets(pre, mu), 'meets_post': meets(post, mu-x),
            'alpha': str(alpha), 's_assumed': str(s),
            'assumptions': 'Simple random sample without replacement; K complete and correct; perfect reference standard, or independent detections with a common s and no false positives; post requires recovering x; unit and stage fixed. Does not cover search losses.'}


def minimum_sample(N, m, alpha='0.05'):
    """Smallest n for M_U <= m, if x=0 and s=1."""
    check_int('N', N); check_int('m', m)
    a, _ = parameters(N, 0, 0, alpha, 1)
    if m >= N:
        return 0
    lo, hi = 0, N
    while lo < hi:
        mid = (lo+hi)//2
        if exact_tail(N, m+1, mid, 0) <= a:
            hi = mid
        else:
            lo = mid+1
    return lo


def plan(N, K, R=None, L=None, alpha='0.05'):
    check_int('N', N); check_int('K', K)
    if R is None and L is None:
        raise ValueError('Provide R and/or L')
    m = N
    if R is not None:
        r = frac(R)
        if not 0 < r <= 1:
            raise ValueError('R must be in (0,1]')
        if K == 0:
            raise ValueError('K=0: zero findings does not demonstrate positive recall')
        m = min(m, math.floor(K*(1-r)/r))
    if L is not None:
        check_int('L', L)
        m = min(m, L)
    return {'M_U_max': m, 'min_n_if_x_zero_s_1': minimum_sample(N, m, alpha),
            'K_scenario': K, 'N': N, 'alpha': str(alpha),
            'warning': 'Scenario with zero findings and a perfect reference standard; does not guarantee approval.'}


def check_budget(alphas, global_alpha):
    a, values = frac(global_alpha), [frac(i) for i in alphas]
    if not 0 < a < 1 or not values or any(not 0 < i < 1 for i in values):
        raise ValueError('Alphas must be in (0,1), with a non-empty family')
    return sum(values) <= a


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    for name in ('limit', 'plan'):
        q = sub.add_parser(name)
        for arg in ('N', 'K'):
            q.add_argument('--'+arg, type=int, required=True)
        q.add_argument('--R'); q.add_argument('--L', type=int)
        q.add_argument('--alpha', default='0.05')
        if name == 'limit':
            q.add_argument('--n', type=int, required=True)
            q.add_argument('--x', type=int, required=True)
            q.add_argument('--s', default='1')
    q = sub.add_parser('budget'); q.add_argument('--global-alpha', required=True)
    q.add_argument('alphas', nargs='+')
    sub.add_parser('example')
    a = p.parse_args()
    try:
        if a.cmd == 'limit':
            out = evaluate(a.N,a.n,a.x,a.K,a.R,a.L,a.alpha,a.s)
        elif a.cmd == 'plan':
            out = plan(a.N,a.K,a.R,a.L,a.alpha)
        elif a.cmd == 'budget':
            out = {'sum_within_budget': check_budget(a.alphas,a.global_alpha)}
        else:
            out = {'scenarios': [dict(x=x, **evaluate(3000,600,x,120,'0.95',s=s))
                                 for x,s in [(0,1),(0,'0.9'),(0,'0.8'),(1,1)]],
                   'planning': [plan(3000,120,r) for r in ['0.95','0.98']]}
        print(json.dumps(out, ensure_ascii=False, indent=2))
    except (ValueError, ArithmeticError, ImportError) as e:
        p.error(str(e))


if __name__ == '__main__':
    main()

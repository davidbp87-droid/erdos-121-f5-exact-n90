#!/usr/bin/env python3
"""Exact F_5(N) for N=69..90 (Erdos #121) via CP-SAT decisions.
F_5(N): largest A subset [1,N] with no 5 distinct elements whose product
is a square. Requires ortools (pip install ortools)."""
import itertools, json, time, sys
from collections import defaultdict
try:
    from ortools.sat.python import cp_model
except ImportError:
    sys.path.insert(0, '../.i1scratch/pylibs')
    from ortools.sat.python import cp_model

def masks(N):
    primes = []
    def mask(n):
        m = 0; d = 2
        while d * d <= n:
            c = 0
            while n % d == 0:
                n //= d; c ^= 1
            if c:
                if d not in primes: primes.append(d)
                m ^= 1 << primes.index(d)
            d += 1 if d == 2 else 2
        if n > 1:
            if n not in primes: primes.append(n)
            m ^= 1 << primes.index(n)
        return m
    return [0] + [mask(i) for i in range(1, N + 1)]

def forbidden(N):
    mk = masks(N); pairs = defaultdict(list)
    for i, j in itertools.combinations(range(1, N + 1), 2):
        pairs[mk[i] ^ mk[j]].append((i, j))
    seen = set()
    for i, j, k in itertools.combinations(range(1, N + 1), 3):
        for a, b in pairs.get(mk[i] ^ mk[j] ^ mk[k], ()):
            if a > k: seen.add((i, j, k, a, b))
    return sorted(seen)

def decide(N, F, k):
    """Is there a valid set of size >= k? Returns (status, witness)."""
    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f'x{i}') for i in range(N)]
    for s in F:
        model.Add(sum(xs[v - 1] for v in s) <= 4)
    model.Add(sum(xs) >= k)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 600
    s.parameters.num_search_workers = 2
    st = s.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'SAT', [i + 1 for i in range(N) if s.Value(xs[i])]
    if st == cp_model.INFEASIBLE:
        return 'INFEASIBLE', None
    return str(st), None

def main():
    results = {}
    F69 = forbidden(69)
    st, wit = decide(69, F69, 46)
    assert st == 'SAT' and len(wit) >= 46, st
    wit = wit[:46]
    t = time.time(); st2, _ = decide(69, F69, 47)
    assert st2 == 'INFEASIBLE', st2
    print(f'N=69 F=46 (OEIS A373178 a(69)=46) infeas47 t={time.time()-t:.1f}', flush=True)
    results[69] = {'F': 46, 'witness': wit}
    Fval = 46
    for N in range(70, 91):
        F = forbidden(N); t = time.time()
        st, wit = decide(N, F, Fval + 1)
        if st == 'SAT':
            Fval += 1; wit = wit[:Fval]
        else:
            assert st == 'INFEASIBLE', (N, st)
            wit = results[N - 1]['witness']
        results[N] = {'F': Fval, 'witness': wit}
        print(f'N={N} F={Fval} decision>={Fval if st=="SAT" else Fval+1} {st} '
              f'forbidden={len(F)} t={time.time()-t:.1f}', flush=True)
    with open('results.json', 'w') as f:
        json.dump({str(k): v for k, v in results.items()}, f, indent=1)
    print('DONE', [results[N]['F'] for N in range(69, 91)])

if __name__ == '__main__':
    main()

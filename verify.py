#!/usr/bin/env python3
"""Stdlib verifier for publish-121 results.json.
Checks witnesses directly (no solver): size, range, and that no 5
distinct elements multiply to a square. Exactness of the upper bound
rests on the CP-SAT infeasibility decisions in solve.log (declared
solver trust); this script checks everything checkable without a
solver, plus negative controls."""
import itertools, json, sys
from math import isqrt, prod

OEIS_A373178_1_70 = [1,2,3,4,5,5,6,7,7,7,8,8,9,10,10,10,11,11,12,12,
 13,13,14,15,15,16,17,18,19,19,20,20,20,21,21,21,22,23,23,24,25,26,
 27,28,29,30,31,31,31,31,32,33,34,34,34,35,36,37,38,39,40,41,42,42,
 42,43,44,45,46,46]

def valid(A):
    if len(set(A)) != len(A): return False
    for s in itertools.combinations(sorted(A), 5):
        p = prod(s); r = isqrt(p)
        if r * r == p: return False
    return True

def main():
    res = json.load(open('results.json'))
    ok = True
    for N in range(69, 91):
        e = res[str(N)]; A = e['witness']
        good = (len(A) == e['F'] and all(1 <= x <= N for x in A) and valid(A))
        print(N, e['F'], 'witness-ok' if good else 'WITNESS-FAIL')
        ok &= good
    # consistency with OEIS at the overlap
    assert res['69']['F'] == OEIS_A373178_1_70[68] == 46
    assert res['70']['F'] == OEIS_A373178_1_70[69] == 46
    # monotonicity and unit increments
    Fs = [res[str(N)]['F'] for N in range(69, 91)]
    assert all(Fs[i+1] - Fs[i] in (0, 1) for i in range(len(Fs)-1))
    # negative controls
    assert not valid([1,2,3,4,6,7,8])          # 1*2*3*4*6 = 12^2
    assert valid([1,2,3,4,5,7,8])              # OEIS example a(8)=7
    A = res['90']['witness']
    assert not valid(A + [A[0]])               # duplicate rejected
    print('negative controls ok')
    print('PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()

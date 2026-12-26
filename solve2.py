#!/usr/bin/env python3
"""Second implementation for publish-121 anchors: minimum-deletions
(hitting set) formulation. For anchor N with claimed F, decides
whether <= N-F-1 deletions can hit every forbidden 5-set
(must be INFEASIBLE). Needs ortools."""
import itertools, json, sys, time
from collections import defaultdict
try:
    from ortools.sat.python import cp_model
except ImportError:
    sys.path.insert(0, '../.i1scratch/pylibs')
    from ortools.sat.python import cp_model
from solve import forbidden

res = json.load(open('results.json'))
for N in (69, 75, 80, 85, 90):
    F = res[str(N)]['F']; d = N - F
    forb = forbidden(N); t = time.time()
    model = cp_model.CpModel()
    ys = [model.NewBoolVar(f'y{i}') for i in range(N)]
    for s in forb:
        model.Add(sum(ys[v-1] for v in s) >= 1)
    model.Add(sum(ys) <= d - 1)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 900
    s.parameters.num_search_workers = 2
    st = s.Solve(model)
    print(f'N={N} F={F} deletions<={d-1} status={st} t={time.time()-t:.1f}',
          flush=True)
    assert st == cp_model.INFEASIBLE
print('DONE anchors agree')

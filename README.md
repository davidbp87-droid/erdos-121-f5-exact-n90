# Erdős problem #121 — exact F_5(N) for N = 71..90

Author: David Balsa <davidbp87@gmail.com>
Date: 2026-12-26
Status: finite partial advance (exact finite table). This is **not** a
solution of Erdős problem #121 and is not prize-eligible. Not peer
reviewed.

## Exact claim

Let F_5(N) be the largest size of a subset A of {1,...,N} such that no
5 distinct elements of A multiply to a perfect square. Then

    N     71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90
    F_5   47 47 48 49 49 50 50 51 52 53 53 54 55 56 56 57 58 59 60 61

with F_5(69) = F_5(70) = 46 recomputed as controls. Witness sets for
every N = 69..90 are in results.json.

## Relation to the problem and prior work (declared honestly)

Erdős problem #121 asked whether F_5(N) = (1-o(1))N. The answer is no:
Erdős–Sárközy–Sós (1995) proved F_5(N) >> N and Tao (2024, "On product
representations of squares", arXiv:2405.11610) proved
F_k(N) <= (1-c_k+o(1))N for every fixed k >= 4. The asymptotic constant
for F_5(N)/N is unknown. This package only extends the exact finite
table; it says nothing about the asymptotic question.

Prior exact values: OEIS A373178 lists F_5(N) for N = 1..70, ending
F_5(69) = F_5(70) = 46 (checked 2026-12-26; the sequence page shows no
b-file in its LINKS section). The values for N = 71..90 above were not
located in OEIS (including b-file/Links), in Erdős Problem a Day
submissions, or in Zenodo/DataCite/web searches for December 2026
claims, all checked 2026-12-26 before computing. "Not located" is a
search result, not a proof of absence, and no claim of absolute
bibliographic novelty is made. This problem is not untouched
territory: the asymptotic question is settled and the finite table
exists to N = 70.

## Method

A 5-set has square product iff the xor of the prime-exponent parity
vectors (squarefree kernels) of its elements is zero. All forbidden
5-sets in [1,N] are enumerated exactly (129,626 of them at N = 90) by
a pair/triple meet-in-the-middle over kernel masks. F_5 is then pinned
incrementally: F_5(N) is F_5(N-1) or F_5(N-1)+1, decided by a CP-SAT
(OR-Tools) feasibility problem "valid set of size >= F_5(N-1)+1" with
one constraint sum <= 4 per forbidden 5-set. solve.py reruns the whole
computation (needs `pip install ortools`); solve.log records every
decision and its status.

Trust boundary: the upper bounds rest on CP-SAT infeasibility
certificates, which are solver-trusted (no DRAT-style proof is
shipped). The lower bounds are explicit witnesses checked directly.

## Verification

verify.py (standard library only, no solver) checks every witness in
results.json directly: correct size, elements in [1,N], and no 5
distinct elements with square product (exact integer arithmetic);
consistency with OEIS A373178 at N = 69, 70; monotonicity with unit
increments; and negative controls (a set containing 1*2*3*4*6 = 12^2
is rejected, the OEIS example {1,2,3,4,5,7,8} is accepted, a
duplicated element is rejected). It prints PASS. A second,
differently formulated computation (minimum-deletions hitting set,
solve2.py / solve2.log) reproduces the anchor values
F_5(69), F_5(75), F_5(80), F_5(85), F_5(90).

## Files

- solve.py, solve.log — main CP-SAT computation
- solve2.py, solve2.log — independent deletions-formulation anchors
- verify.py — standard-library witness verifier (prints PASS)
- results.json — F_5(N) and a witness set for each N = 69..90
- SUBMISSION.md — signed submission statement
- SHA256SUMS — checksums

## Reviewer note (Erdős Problem a Day review, 2026-12-27, submission cewz7f: VERIFIED)

Witnesses check and upper bounds were confirmed by the reviewer with a
different solver. The reviewer notes these look like new terms for
OEIS A373178, if submitted there; no OEIS submission is claimed here.
Still finite/partial, no prize.

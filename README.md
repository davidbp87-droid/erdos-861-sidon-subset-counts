# Erdős Problem #861: number A(N) of Sidon subsets, N ≤ 60 (confirmation of OEIS A143823)

## Claim (finite partial advance; not a solution of #861, no prize claim)

A(N) = number of Sidon subsets of {1,…,N} (including the empty set;
Sidon: all pair sums a+b, a ≤ b, distinct). Exact values for
N = 1..60 are in `data.csv`; the last values are

A(55) = 23333893, A(56) = 28166635, A(57) = 33911490,
A(58) = 40821696, A(59) = 48993329, **A(60) = 58779855**.

With f(60) = 10 (largest Sidon subset; 10-mark Golomb ruler of
length 55 fits, 11 marks need length 72), log2 A(60) ≈ 25.81, so
log2 A(60)/f(60) ≈ 2.58, inside the known asymptotic window
[1.16, 6.442] for log2 A(N)/f(N). This finite table proves no
asymptotic statement. Enumeration stopped at N = 60 (340,692,305
search nodes; each further N costs ≈1.2× the previous, machine
shared, `nice -n 10`).

## Prior work (declared honestly)

- #861 (Cameron–Erdős) asked whether A(N)/2^{f(N)} → ∞ and whether
  A(N) = 2^{(1+o(1))f(N)}. Both are settled: Saxton–Thomason (2015)
  gives A(N) ≥ 2^{(1.16+o(1))f(N)}; Kohayakawa–Lee–Rödl–Samotij
  (2015) gives A(N) ≤ 2^{(6.442+o(1))f(N)}. Erdős Problem a Day
  lists #861 as SOLVED.
- OEIS A143823 tabulates Sidon-subset counts and A143824 the
  maximum size f(N); A325879/A382395 are the maximal/maximum-sized
  variants (see the sibling #862 package). Correction (2026-12-27,
  after the Erdős Problem a Day review 8rscxt): the A143823 b-file
  (https://oeis.org/A143823/b143823.txt, downloaded and checked
  term by term on 2026-12-27) already runs to n=100 and agrees
  with every value above. The whole table is therefore known; this
  run stands as an independent confirmation, not an extension.
  The earlier statement that the b-file extent could not be
  retrieved was a search failure, now corrected.

## Novelty check (2026-12-26)

Checked before computing: erdosproblems.com/861 statement and
references; erdosproblemaday.com board (SOLVED, no finite-table
submission located); Zenodo/DataCite and web search for Erdős 861
December 2026 claims (none located); OEIS keyword/term searches for
A143823 and the initial terms (sequence page not retrieved, see
limitation above). No earlier A(N) table to N = 60 was located in
those sources, subject to that limitation (superseded by the
2026-12-27 correction above: A143823 already covers n<=100).

## Method and exactness

`count861.c N N` decides elements 1..N in increasing order,
maintaining positive differences as a two-word bitmask; adding k is
allowed iff the new differences k−a are pairwise distinct and
disjoint from existing differences (equivalent to distinct pair
sums). Every leaf is one Sidon subset; counts are exact 64-bit
integers, node counts in `data.csv`.
`verify_independent.py` is an independent sum-based implementation:
brute force over all subsets for N ≤ 16 and backtracking for
N ≤ 25, matching `data.csv`, with negative controls ([1,2,3] not
Sidon; [1,2,5,7] Sidon).

## Reproduce

    ./run.sh
    gcc -O3 -o count861 count861.c
    nice -n 10 ./count861 60 60

Not peer reviewed.

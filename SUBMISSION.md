# Submission — Erdős Problem #861 (finite partial advance)

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-26
- Publication consent: yes
- AI disclosure: prepared with AI assistance (Muse (Meta) Spark 1.3).
  David Balsa authorized this work and did not personally check the
  mathematics. Not peer reviewed.

Exact A(N), number of Sidon subsets of {1,…,N} including empty,
for N ≤ 60; A(60) = 58779855. #861 is already settled
asymptotically (Saxton–Thomason; Kohayakawa et al.); finite table
only. Correction 2026-12-27: OEIS A143823's b-file runs to n=100
and agrees term by term (checked directly); this table is a
confirmation of known values, not an extension.

Claim, exactness, prior work and novelty check: see README.md.
Verification: `./run.sh` (includes negative controls).
This is a finite partial advance only; it does not solve Erdős
Problem #861 and no prize eligibility is claimed.

Repository: https://github.com/davidbp87-droid/erdos-861-sidon-subset-counts

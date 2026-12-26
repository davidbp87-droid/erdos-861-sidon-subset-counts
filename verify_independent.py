#!/usr/bin/env python3
import csv, itertools
def is_sidon(A):
    sums=[a+b for i,a in enumerate(A) for b in A[i:]]
    return len(sums)==len(set(sums))
assert not is_sidon([1,2,3])
assert is_sidon([1,2,5,7])
rows={int(r["N"]):int(r["A_N_incl_empty"]) for r in csv.DictReader(open("data.csv"))}
for N in range(1,17):
    c=sum(1 for mask in range(1<<N)
          if is_sidon([i+1 for i in range(N) if mask>>i&1]))
    assert c==rows[N],(N,c,rows[N]); print("brute",N,c)
def count_bt(N):
    cnt=0
    def rec(k,chosen,sums):
        nonlocal cnt
        if k> N: cnt+=1; return
        rec(k+1,chosen,sums)
        new={k+a for a in chosen+[k]}
        if not (new & sums):
            rec(k+1,chosen+[k],sums|new)
    rec(1,[],set()); return cnt
for N in range(17,26):
    c=count_bt(N); assert c==rows[N],(N,c,rows[N]); print("backtrack",N,c)
assert rows[60]==58779855
print("ALL CHECKS PASSED")

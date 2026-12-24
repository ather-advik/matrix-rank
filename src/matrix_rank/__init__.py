from __future__ import annotations

def solve(A,tol=1e-10):
    if not A or not A[0] or any(len(r)!=len(A[0]) for r in A) or tol<=0: raise ValueError("rectangular matrix and positive tolerance required")
    M=[list(map(float,r)) for r in A]; m,n=len(M),len(M[0]); rank=0
    for c in range(n):
        p=max(range(rank,m),key=lambda i:abs(M[i][c]),default=rank)
        if rank>=m or abs(M[p][c])<=tol: continue
        M[rank],M[p]=M[p],M[rank]; q=M[rank][c]; M[rank]=[x/q for x in M[rank]]
        for i in range(m):
            if i!=rank: q=M[i][c]; M[i]=[x-q*y for x,y in zip(M[i],M[rank])]
        rank+=1
        if rank==m: break
    return rank

#!/usr/bin/env python3
"""Exact independent check of lambda_m^NC - lambda_m^C = (2*3^(m-1)+1)/36.

Builds the pinned Sierpinski graph, forms the cycle-space projector P_m in exact rational
arithmetic and compares the Gram traces of the projected connection forms directly:
lambda^NC - lambda^C = (1/4) (sum_a |P q_a|^2 - |P sum_a q_a|^2).
It does not use the Green-pair formula (2) of CYCLE_GREEN_PAIR_RECURSION.md, but it checks
finitely many levels and is not a proof of the induction.

Usage: ET_PATH=<checkout of Evgeny-Theorem at the pinned revision> python3 computational/green_pair_exact_check.py [max_level]
"""
import os
from pathlib import Path
UPSTREAM = Path(os.environ.get("ET_PATH", Path(__file__).resolve().parents[1] / "external" / "Evgeny-Theorem"))
import importlib.util, sys
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location("sg",str(UPSTREAM / "src" / "graph" / "sg_graph.py"))
m_=importlib.util.module_from_spec(spec); spec.loader.exec_module(m_)

def solve(A, rhs):  # exact Gauss-Jordan, A square list of lists of Fractions, rhs list of columns
    n=len(A); M=[row[:]+[c[i] for c in rhs] for i,row in enumerate(A)]
    k=len(rhs)
    for c in range(n):
        p=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[p]=M[p],M[c]
        inv=1/M[c][c]; M[c]=[x*inv for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [[M[i][n+j] for i in range(n)] for j in range(k)]

def check(m):
    verts,edges,faces=m_.sg_tree_graph_with_faces(m)
    n=len(verts); c0=min(range(n),key=lambda i:(verts[i][0],verts[i][1]))
    assert verts[c0]==(0,0) or tuple(verts[c0])==(0,0)
    E=sorted({tuple(sorted(e)) for e in edges}); idx={e:i for i,e in enumerate(E)}
    # flux edges by face-traversal index, +1 in increasing-index orientation
    q=[[F(0)]*len(E) for _ in range(3)]
    for i,f in enumerate(faces):
        e=tuple(sorted((f[0],f[1]))); q[i%3][idx[e]]=F(1)
    keep=[v for v in range(n) if v!=c0]; pos={v:i for i,v in enumerate(keep)}
    def Bmul(x):  # B x : vertex vector (non-c0), -1 at lower endpoint, +1 at higher
        out=[F(0)]*len(keep)
        for (a,b),xe in zip(E,x):
            if xe:
                if a in pos: out[pos[a]]-=xe
                if b in pos: out[pos[b]]+=xe
        return out
    L=[[F(0)]*len(keep) for _ in keep]
    for a,b in E:
        for u,v,s in ((a,a,1),(b,b,1),(a,b,-1),(b,a,-1)):
            if u in pos and v in pos: L[pos[u]][pos[v]]+=s
    bs=[Bmul(x) for x in q]
    sol=solve(L,bs)                      # L^{-1} b_a
    def BT(y): # B^T y on edges
        return [(y[pos[b]] if b in pos else 0)-(y[pos[a]] if a in pos else 0) for a,b in E]
    Pq=[[x-y for x,y in zip(q[a],BT(sol[a]))] for a in range(3)]
    dot=lambda u,v:sum(x*y for x,y in zip(u,v))
    # sanity: projection kills boundaries
    assert all(all(v==0 for v in Bmul(p)) for p in Pq)
    s=[F(a+b+c) for a,b,c in zip(*Pq)]
    lamNC=sum(dot(p,p) for p in Pq)/4; lamC=dot(s,s)/4
    return len(verts),len(E),lamNC-lamC
for m in range(1,int(sys.argv[1] if len(sys.argv)>1 else 5)+1):
    nv,ne,d=check(m); want=F(2*3**(m-1)+1,36)
    print(m,nv,ne,d,want,d==want,flush=True)

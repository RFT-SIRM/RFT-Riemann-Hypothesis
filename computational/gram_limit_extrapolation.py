#!/usr/bin/env python3
"""Numerical extrapolation of lambda^NC_m / N_m and lambda^C_m / N_m (Section 3c of
proof_audit/RH_BRIDGE_RESEARCH.md; floating point diagnostic, not a proof).

Solves the reduced graph Laplacian system with a sparse LU factorization for m = 1..9 and prints
the values, the ratios of consecutive differences and Aitken extrapolations.

Usage: ET_PATH=<Evgeny-Theorem checkout at the pinned revision> python3 computational/gram_limit_extrapolation.py
Needs numpy and scipy.
"""
import os
from pathlib import Path
UPSTREAM = Path(os.environ.get("ET_PATH", Path(__file__).resolve().parents[1] / "external" / "Evgeny-Theorem"))
import importlib.util, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
spec=importlib.util.spec_from_file_location("sg",str(UPSTREAM / "src" / "graph" / "sg_graph.py"))
sg=importlib.util.module_from_spec(spec); spec.loader.exec_module(sg)
def lam(m):
    V,E,Fc=sg.sg_tree_graph_with_faces(m); n=len(V)
    El=sorted({tuple(sorted(e)) for e in E}); idx={e:i for i,e in enumerate(El)}; ne=len(El)
    q=np.zeros((ne,3))
    for i,f in enumerate(Fc): q[idx[tuple(sorted((f[0],f[1])))],i%3]=1
    a=np.array([e[0] for e in El]); b=np.array([e[1] for e in El]); r=np.arange(ne)
    B=sp.csr_matrix((np.r_[-np.ones(ne),np.ones(ne)],(np.r_[a,b],np.r_[r,r])),shape=(n,ne))
    Br=B[1:,:]; L=(Br@Br.T).tocsc()
    X=sl.splu(L).solve(Br@q)
    Pq=q-Br.T@X
    nc=(Pq**2).sum()/4; s=Pq.sum(1); return n,nc,float((s*s).sum())/4
MAX_LEVEL = int(os.environ.get("RH_BRIDGE_MAX_LEVEL", "9"))
if not 3 <= MAX_LEVEL <= 9:
    raise SystemExit("RH_BRIDGE_MAX_LEVEL must be between 3 and 9")
vals=[]
for m in range(1, MAX_LEVEL + 1):
    n,nc,c=lam(m); vals.append((n,nc,c)); print(m,n,nc/n,c/n,flush=True)
x=[v[1]/v[0] for v in vals]; y=[v[2]/v[0] for v in vals]
for nm,s in (("NC/N",x),("C/N",y)):
    d=np.diff(s); print(nm,"diffs",d[-5:],"ratios",d[1:]/d[:-1])
    # Richardson with ratio 1/3 then Aitken
    ait=[s[i]-(s[i+1]-s[i])**2/((s[i+2]-s[i+1])-(s[i+1]-s[i])) for i in range(len(s)-2)]
    print(nm,"Aitken",ait[-4:])
last_level = len(vals)
expected_difference = (2 * 3 ** (last_level - 1) + 1) / (36 * vals[-1][0])
print(f"difference at m={last_level}", x[-1] - y[-1], f"all-level formula at m={last_level}:", expected_difference)

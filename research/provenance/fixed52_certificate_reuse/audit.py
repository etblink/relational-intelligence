"""Assess FIXED52 rank receipt, with hypothetical evaluation withdrawals.

Run python audit.py source_rank.json source_inventory.json > results.json.
No raw occupation evaluation or Gaussian integration is performed.
"""
import sys, json, hashlib
from itertools import permutations
from math import prod, isqrt
from pathlib import Path
import sympy as sp

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read_pinned(path, pin):
    data = Path(path).read_bytes()
    require(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==pin,path)
    return json.loads(data)

r=read_pinned(sys.argv[1],"8d3b19eb15118e59ffc479bafbe557ae777948c2")
inv=read_pinned(sys.argv[2],"a8504426463355ae38e5d063186506d5ff6cbfcc")
prime=r["prime"]
require(prime==1000003 and all(prime%i for i in range(2,isqrt(prime)+1)),"prime")
static=[(t,None) for t in inv["checked_static_points"]]
aggregate=[(t,None) for t in inv["complete_direction_sets"]]
# Independent diagonal representative: equal positive entries share the first
# equal-axis diagonal; zero components are source zeros.
matrix=[]
for tag,_ in static:
    for a,x in enumerate(tag):
        if x=='0' or tag in inv["complete_direction_sets"] or f"{tag.index(x)}"*2 in inv["checked_partial_directions"].get(tag,[]):
            matrix.append((tag,a))
require(matrix==[tuple(z) for z in r["checked_matrix_components"]],"matrix labels")
require([t for t,_ in static]==r["checked_static_points"] and [t for t,_ in aggregate]==r["checked_aggregate_points"],"scalar labels")

def basis(n,mat,divisible=False):
    # Monomials in squared singular values, symmetrized over all axes for
    # scalars and over the two nondistinguished axes for matrix components.
    triples=[(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
    if mat:
        return [e for e in triples if e[1]>=e[2] and (not divisible or e[0]>0)]
    return [e for e in triples if e[0]>=e[1]>=e[2]]

def values(labels,terms):
    out=[]
    for t,a in labels:
        g=[int(x)**2 for x in t]
        if a is not None:
            g=[g[a]]+[g[j] for j in range(3) if a!=j]
        out.append([sum(prod(x**k for x,k in zip(g,v)) for v in
                        (set(permutations(e)) if a is None else {(e[0],e[1],e[2]),(e[0],e[2],e[1])}))
                    for e in terms])
    return out

def mod_rank(rows,n):
    A=[[x%prime for x in row] for row in rows]
    ids=list(range(len(rows))); k=0; piv=[]
    for j in range(n):
        i=next((i for i in range(k,len(rows)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k];ids[k],ids[i]=ids[i],ids[k]
        A[k]=[v*pow(A[k][j],-1,prime)%prime for v in A[k]]
        for i in range(k+1,len(rows)):
            c=A[i][j]
            if c: A[i]=[(v-c*w)%prime for v,w in zip(A[i],A[k])]
        piv.append(j); k+=1
        if k==len(rows): break
    # Independently evaluate a square minor over Z when needed.
    return k,ids[:k],piv

def test(rows,n,labels,withdraw=None):
    k,ix,piv=mod_rank(rows,n)
    if k==n:
        return dict(rank=k,retained_full=True)
    # If reduction modulo p drops rank, do not infer rational rank loss.
    S=sp.Matrix(rows) if rows else sp.zeros(0,n)
    null=S.nullspace()
    require(k<=n-len(null),"modular bound")
    if not null: return dict(rank=n,retained_full=True,rational_fallback=True)
    vecs=[]
    for v in null:
        w=[int(x*sp.ilcm(*([sp.denom(x) for x in v]+[1,1]))) for x in v]
        require(any(w) and all(sum(a*b for a,b in zip(row,w))==0 for row in rows),"kernel witness")
        if withdraw is not None:
            require(any(sum(a*b for a,b in zip(row,w))!=0 for row in withdraw),"lost direction")
        vecs.append(w)
    return dict(rank=n-len(null),retained_full=False,kernel=vecs)

groups={}
oldcases=0
for family,degrees in r["degrees"].items():
    kind="matrix" if family in ("nu","t") else ("static" if family in ("mass","y","v") else "aggregate")
    labels={"matrix":matrix,"static":static,"aggregate":aggregate}[kind]
    for d,case in degrees.items():
        n=int(d)//2
        terms=basis(n,kind=="matrix")
        require(len(terms)==case["columns"] and len(labels)==case["rows_checked"],(family,d))
        k=(kind,n)
        groups.setdefault(k,[]).append(f"{family}:{d}")
        oldcases+=1
require(oldcases==54,"case count")
out={"case_count":oldcases,"design_count":len(groups),"designs":{}}
for (kind,n),cases in sorted(groups.items()):
    labels={"matrix":matrix,"static":static,"aggregate":aggregate}[kind]
    terms=basis(n,kind=="matrix")
    rows=values(labels,terms)
    rank,ids,piv=mod_rank(rows,len(terms))
    require(rank==len(terms),"baseline")
    # Nonzero determinant computed by separate exact integer determinant.
    determinant=int(sp.Matrix([rows[i] for i in ids]).det(method="domain-ge"))
    require(determinant%prime!=0,"minor")
    deletions={}
    for tag in sorted(set(t for t,a in labels)):
        keep=[row for row,(t,a) in zip(rows,labels) if t!=tag]
        drop=[row for row,(t,a) in zip(rows,labels) if t==tag]
        result=test(keep,len(terms),labels,drop)
        if not result["retained_full"]: deletions[tag]=result
    info=dict(cases=cases,rows=len(rows),columns=len(terms),terms=terms,minor_labels=[labels[i] for i in ids],minor_det_mod=determinant%prime,fixture_losses=deletions)
    if kind=="matrix":
        reduced=basis(n,True,True)
        nonzero_labels=[(t,a) for t,a in labels if t[a]!='0']
        R=values(nonzero_labels,reduced)
        k,ix,_=mod_rank(R,len(reduced))
        require(k==len(reduced),"restricted basis")
        det=int(sp.Matrix([R[i] for i in ix]).det(method="domain-ge"))
        require(det%prime!=0,"restricted minor")
        info["divisible_by_distinguished_squared_coordinate"] = dict(rows=len(R),columns=len(reduced),terms=reduced,minor_labels=[nonzero_labels[i] for i in ix],minor_det_mod=det%prime,
            critical_positive_rows=[z for j,z in enumerate(nonzero_labels) if not test(R[:j]+R[j+1:],len(reduced),nonzero_labels,[R[j]])["retained_full"]])
        if n==9:
            info["critical_rows"]=[dict(label=z,**v) for j,z in enumerate(labels) if not (v:=test(rows[:j]+rows[j+1:],len(terms),labels,[rows[j]]))["retained_full"]]
            # Keep actual explicit witness for the 134 direction if lost.
    if kind=="aggregate" and n==8:
        candidates=[(t,None) for t,_ in static if (t,None) not in labels]
        info["candidate_single_repairs"]={}
        for tag,v in deletions.items():
            require(len(v["kernel"])==1,"aggregate single loss")
            w=v["kernel"][0]
            info["candidate_single_repairs"][tag]=[z[0] for z,row in zip(candidates,values(candidates,terms)) if sum(a*b for a,b in zip(row,w))]
    if kind=="matrix" and n==9:
        candidates=[(t,a) for t,_ in static for a,x in enumerate(t)
                    if x!='0' and a==t.index(x) and (t,a) not in labels]
        repair={}
        for j,z in enumerate(nonzero_labels):
            if z not in info["divisible_by_distinguished_squared_coordinate"]["critical_positive_rows"]: continue
            loss=test(R[:j]+R[j+1:],len(reduced),nonzero_labels,[R[j]])
            require(len(loss["kernel"])==1,"component single loss")
            w=loss["kernel"][0]
            repair[f"{z[0]}:{z[1]}"]=[c for c,row in zip(candidates,values(candidates,reduced)) if sum(a*b for a,b in zip(row,w))]
        info["divisible_by_distinguished_squared_coordinate"]["candidate_single_repairs"]=repair
    out["designs"][f"{kind}:{2*n}"]=info

# Negative controls: duplicate a column; 1D same-row individual/joint loss.
require(not test([[1,1],[2,2]],2,[])["retained_full"],"duplicate column")
require(test([[1]],1,[])["retained_full"] and not test([],1,[])["retained_full"],"joint withdrawal")
print(json.dumps(out,separators=(",",":")))

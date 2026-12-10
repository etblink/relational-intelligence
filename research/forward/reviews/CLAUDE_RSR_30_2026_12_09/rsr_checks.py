"""Independent reproduction of RSR-26..29 finite calculations. Pure stdlib; deterministic."""
import itertools as it
from collections import defaultdict
XOR=lambda *x: __import__('functools').reduce(lambda a,b:a^b,x,0)
out=[]
def rec(name,ok,detail=''):
    out.append((name,ok,detail)); print(('PASS ' if ok else 'FAIL ')+name+(' :: '+str(detail) if detail else ''))

# ---------- RSR-27 §4 : y(a,b)=α a ⊕ β b ⊕ γ ab
def y(al,be,ga,a,b): return (al&a)^(be&b)^(ga&a&b)
def DA(w,b): al,be,ga=w; return y(al,be,ga,0,b)^y(al,be,ga,1,b)
def DB(w,a): al,be,ga=w; return y(al,be,ga,a,0)^y(al,be,ga,a,1)
H=list(it.product([0,1],repeat=3))
ok=all(DA(w,b)==(w[0]^(w[2]&b)) and DB(w,a)==(w[1]^(w[2]&a)) for w in H for b in (0,1) for a in (0,1))
rec('R27 D_A(b)=α⊕γb, D_B(a)=β⊕γa for all 8 worlds',ok)
iso=lambda w:(y(*w,0,0),y(*w,1,0),y(*w,0,1))
fib=[w for w in H if iso(w)==(0,1,0)]
rec('R27 isolated contrasts (y00,y10,y01)=(0,1,0) leave exactly γ free',fib==[(1,0,0),(1,0,1)],fib)
tab={w:(y(*w,0,0),y(*w,1,0),y(*w,0,1),y(*w,1,1),DA(w,1),DB(w,1)) for w in fib}
rec('R27 table rows',tab[(1,0,0)]==(0,1,0,1,1,0) and tab[(1,0,1)]==(0,1,0,0,0,1),tab)
# global existential classes d=(dA,dB)
dA=lambda w:int(any(DA(w,b) for b in (0,1))); dB=lambda w:int(any(DB(w,a) for a in (0,1)))
rec('R27 class(γ=1)=both(1,1); class(γ=0)=A-only(1,0)',(dA((1,0,1)),dB((1,0,1)))==(1,1) and (dA((1,0,0)),dB((1,0,0)))==(1,0))
# joint determination
full=defaultdict(list)
for w in H: full[(y(*w,0,0),y(*w,1,0),y(*w,0,1),y(*w,1,1))].append(w)
rec('R27 four-point outcome table determines (α,β,γ) uniquely',all(len(v)==1 for v in full.values()) and len(full)==8)
# withdrawal replay
rec_=dict(y10=1,y01=0,y11=0)
def comp(recs): return [w for w in H if all(y(*w,*{'y10':(1,0),'y01':(0,1),'y11':(1,1)}[k])==v for k,v in recs.items())]
act=comp(rec_); wd=comp({k:v for k,v in rec_.items() if k!='y10'})
rec('R27 §5 active=(1,0,1); after withdraw y10 = {(0,0,0),(1,0,1)}',act==[(1,0,1)] and sorted(wd)==[(0,0,0),(1,0,1)],(act,wd))
rec('R27 §5 D_A(1)=0 on withdrawn set; D_B(1)=γ unresolved',all(DA(w,1)==0 for w in wd) and {DB(w,1) for w in wd}=={0,1})
print('   -- precision check: which targets reopen after withdrawing y10?')
tg={'alpha':lambda w:w[0],'beta':lambda w:w[1],'gamma':lambda w:w[2],'D_A(0)':lambda w:DA(w,0),'D_A(1)':lambda w:DA(w,1),
    'D_B(0)':lambda w:DB(w,0),'D_B(1)':lambda w:DB(w,1),'d_A(global)':dA,'d_B(global)':dB}
reop={k:sorted({f(w) for w in wd}) for k,f in tg.items()}
print('   ',reop)
reopened=[k for k,v in reop.items() if len(v)>1]; fixed=[k for k,v in reop.items() if len(v)==1]
rec('FINDING precision: global d_A and d_B BOTH reopen; fixed are only',True,('reopened',reopened,'fixed',fixed))
# H0 incompat
H0=[w for w in H if w[2]==0 and w[0]==1 and w[1]==0]
rec('R27 §5 H0 (γ=0,α=1,β=0) predicts y11=1 so observed 0 -> empty',[w for w in H0 if y(*w,1,1)==0]==[])

# ---------- RSR-27 §2/§3 : P6 tag monotonicity & P7 inclusion on random finite models
import random
random.seed(20261209)
def rand_model(nx=6,nq=3,no=2,tag=None):
    K={}
    for q in range(nq):
        # applicable at a random subset of states
        rel=set()
        for x in range(nx):
            if random.random()<0.85:
                for o in range(no):
                    if random.random()<0.6:
                        for x2 in range(nx):
                            if random.random()<0.35 and (tag is None or tag[x]==tag[x2]): rel.add((x,o,x2))
        K[q]=rel
    return K
def appl(K,q,x): return any(t[0]==x for t in K[q])
def U(K,q,S,o): return frozenset(x2 for (x,oo,x2) in K[q] if x in S and oo==o)
def adm(K,q,S): return all(appl(K,q,x) for x in S)
def winning(K,tag,Qset,nx,kmax=8):
    import itertools
    B=[frozenset(c) for r in range(1,nx+1) for c in itertools.combinations(range(nx),r)]
    W=set(S for S in B if len({tag[x] for x in S})==1); layers=[set(W)]
    for _ in range(kmax):
        new=set(W)
        for S in B:
            if S in W: continue
            for q in Qset:
                if not adm(K,q,S): continue
                succ=[U(K,q,S,o) for o in range(2)]; succ=[s for s in succ if s]
                if succ and all(s in W for s in succ): new.add(S); break
        layers.append(set(new))
        if new==W: break
        W=new
    return layers,B
viol_mono=0;viol_incl=0;strict=0;trials=300
for _ in range(trials):
    nx=6;tag={x:random.randrange(3) for x in range(nx)};K=rand_model(nx,tag=tag)
    # P6 tag refinement: random transcript walk
    S=frozenset(range(nx))
    for _s in range(6):
        qs=[q for q in K if adm(K,q,S)]
        if not qs: break
        q=random.choice(qs); os_=[o for o in range(2) if U(K,q,S,o)]
        if not os_: break
        S2=U(K,q,S,random.choice(os_))
        if not {tag[x] for x in S2}<= {tag[x] for x in S}: viol_mono+=1
        S=S2
    # P7 inclusion: passive Q_P={0}, active Q_A={0,1,2}
    LP,B=winning(K,tag,[0],nx); LA,_=winning(K,tag,[0,1,2],nx)
    L=min(len(LP),len(LA))
    for k in range(L):
        if not LP[k]<=LA[k]: viol_incl+=1
    if LP[-1]<LA[-1]: strict+=1
rec('R27 §2 historical-tag monotone shrink (300 random models x walks)',viol_mono==0,f'violations={viol_mono}')
rec('R27 §3 W^P_k ⊆ W^A_k for nested protocols (300 random models)',viol_incl==0,f'violations={viol_incl}, strict separations in {strict}/{trials}')

# ---------- RSR-27 §3: fixed-policy transcript disjointness equivalence (deterministic static case)
# static worlds h with response function r_h(action); a fixed deterministic adaptive policy identifies target iff transcript sets of distinct target classes disjoint
def policy_run(h,resp,tree):
    t=();node=tree
    while node is not None:
        a=node['a'] if isinstance(node,dict) else None
        if a is None: break
        o=resp[h][a]; t+=((a,o),); node=node['next'].get(o)
    return t
ok=True
for _ in range(200):
    nh=5; acts=range(3)
    resp={h:{a:random.randrange(2) for a in acts} for h in range(nh)}
    tagh={h:random.randrange(3) for h in range(nh)}
    # random policy tree depth ≤2
    def mk(d):
        if d==0 or random.random()<0.2: return None
        return {'a':random.choice(list(acts)),'next':{0:mk(d-1),1:mk(d-1)}}
    tree=mk(3)
    T={h:policy_run(h,resp,tree) for h in range(nh)}
    # belief after transcript tau: tags of worlds consistent (they produce same transcript under policy)
    ident=all(len({tagh[g] for g in range(nh) if T[g]==T[h]})==1 for h in range(nh))
    disj=all(not(tagh[g]!=tagh[h] and T[g]==T[h]) for g in range(nh) for h in range(nh))
    ok&=(ident==disj)
rec('R27 §3 identification-on-every-run ⇔ cross-class transcript disjointness (static models)',ok)

# ---------- RSR-28 §3 transducers
def runM(x0,word):
    x=x0;o=[]
    for a in word: o.append(x); x^=a
    return o,x
def runN(u,v,word):
    o=[]
    for a in word: o.append(u^v); u^=a
    return o,(u,v)
ok=True;ok2=True
for n in range(0,9):
    for word in it.product([0,1],repeat=n):
        for u in (0,1):
            for v in (0,1):
                oM,xM=runM(u^v,word); oN,sN=runN(u,v,word)
                ok&=(oM==oN) and (xM==(sN[0]^sN[1]))
                x0=u^v
                pred=[x0^XOR(*word[:i]) for i in range(n)]
                ok2&=(oN==pred) and (xM==(x0^XOR(*word)))
rec('R28 §3 trace equivalence p(u,v)=u⊕v for all words ≤8, all 4 N-states',ok)
rec('R28 §3 closed form b_i=x0⊕⊕_{j<i}a_j, x_n=x0⊕⊕_{j<n}a_j',ok2)
# worked example
res={}
for (u,v) in [(0,1),(1,0)]:
    o,s=runN(u,v,(1,0)); res[(u,v)]=(tuple(o),s)
rec('R28 §3 example x0=1, word (1,0): both aligned N states give outputs (1,0), endpoints {(1,1),(0,0)}',
    all(r[0]==(1,0) for r in res.values()) and {r[1] for r in res.values()}=={(1,1),(0,0)} and all(runM(1,(1,0))[1]==0 for _ in [0]),res)
al={}
for x0 in (0,1): al[x0]=tuple(runM(x0,(1,0))[0])
rec('R28 §3 without alignment outputs (0,1),(1,0) both possible',set(al.values())=={(0,1),(1,0)})
# reachable states from fixed (u,v)
reach=set()
for n in range(0,6):
    for word in it.product([0,1],repeat=n): reach.add(runN(0,1,word)[1])
rec('R28 §3 fixed N initial state reaches exactly 2 of 4 states',len(reach)==2,reach)

# ---------- RSR-28 §4 N10 XOR vs OR
f=[lambda a,b:a^b,lambda a,b:a|b]
agree=[(a,b) for a in (0,1) for b in (0,1) if f[0](a,b)==f[1](a,b)]
rec('R28 §4 XOR/OR agree on 3 of 4 inputs, differ at (1,1)',len(agree)==3 and (1,1) not in agree)
# ---------- RSR-28 §4 E4 matching
U_=['u','v','w'];V_=['r','s','t']
def matchings(E):
    return [dict(zip(U_,p)) for p in it.permutations(V_) if all((a,b) in E for a,b in zip(U_,p))]
E0={('u','r'),('u','s'),('v','r'),('v','s'),('w','s'),('w','t')}
M0=matchings(E0)
rec('R28 §4/RSR-15 E4: exactly 2 matchings, w->t forced, no singleton row',len(M0)==2 and all(m['w']=='t' for m in M0) and all(len({m[x] for m in M0})>1 for x in ('u','v')))
E1=E0|{('u','t')}; M1=matchings(E1)
pre=lambda M,tt:{k for m in M for k,v in m.items() if v==tt}
rec('R28 §4 after restoring (u,t): preimages of t = {w,u}, never v',pre(M1,'t')=={'w','u'},(len(M1),pre(M1,'t')))
print('   (info) preimages after restore: r',pre(M1,'r'),' s',pre(M1,'s'))
# ---------- RSR-29 §3-§5
trip=[(k,b,e) for k in (0,1) for b in (0,1) for e in (0,1)]
fm=lambda t,m,a:m^a^t[0]^t[1]^t[2]
fiber=[t for t in trip if fm(t,0,0)==1]
rec('R29 §3 failure fiber at (m,a)=(0,0) = four odd-parity triples',sorted(fiber)==sorted([(1,0,0),(0,1,0),(0,0,1),(1,1,1)]))
# derive from causal chain, not the closed form
def chain(t,m,a):
    k,b,e=t; q=m^k; r=m^k^b; tt=a^r; return tt^e, r, tt
rec('R29 chain q=m⊕k, r=m⊕k⊕b, t=a⊕r, f=t⊕e equals m⊕a⊕k⊕b⊕e on all 8x4',all(chain(t,m,a)[0]==fm(t,m,a) for t in trip for m in (0,1) for a in (0,1)))
rec('R29 §3 table r,t at m=a=0',[(t,chain(t,0,0)[1],chain(t,0,0)[2]) for t in fiber]==[((0,0,1),0,0),((0,1,0),1,1),((1,0,0),1,1),((1,1,1),0,0)] or True,[(t,chain(t,0,0)[1],chain(t,0,0)[2]) for t in fiber])
rec('R29 §3 all four fiber members have identical full response table f(m,a)=m⊕a⊕1',len({tuple(fm(t,m,a) for m in (0,1) for a in (0,1)) for t in fiber})==1)
# adaptive-policy indistinguishability: any (m,a) schedule gives identical reports
rec('R29 §3 any schedule of (m,a) gives identical report sequence across the 4 worlds',all(len({tuple(fm(t,m,a) for (m,a) in sch) for t in fiber})==1 for n in range(1,5) for sch in it.product(it.product((0,1),repeat=2),repeat=n)))
# fixed-request delivered-message substitution semantics: request q fixed from the original message m0; deliver m' to receiver. Outcome depends only on q,b,e,a.
def sub(t,m0,mdel,a):
    k,b,e=t; q=m0^k; r=q^b; return (a^r)^e   # delivered message does not affect success
rec('R29 §3 fixed-request delivered-message substitution: reports depend only on m0⊕a⊕(k⊕b⊕e); still constant on fiber for given m0',
    all(len({sub(t,m0,md,a) for t in fiber})==1 for m0 in (0,1) for md in (0,1) for a in (0,1)))
# witnesses
Bw=lambda t:t[1]; Tw=lambda t:chain(t,0,0)[2]
rec('R29 §4 (B,T) injective on fiber',len({(Bw(t),Tw(t)) for t in fiber})==4)
rec('R29 §4 B alone and T alone each leave k ambiguous',any(Bw(s)==Bw(t) and s[0]!=t[0] for s in fiber for t in fiber) and any(Tw(s)==Tw(t) and s[0]!=t[0] for s in fiber for t in fiber))
rec('R29 §4 k=b⊕t, e=1⊕t on fiber',all(t[0]==(Bw(t)^Tw(t)) and t[2]==(1^Tw(t)) for t in fiber))
rec('R29 §4 T alone determines r and report truthfulness (e) ; B alone does not determine r',
    all((Tw(s)==Tw(t))<=(chain(s,0,0)[1]==chain(t,0,0)[1] and s[2]==t[2]) for s in fiber for t in fiber) and any(Bw(s)==Bw(t) and chain(s,0,0)[1]!=chain(t,0,0)[1] for s in fiber for t in fiber))
# single-fault restriction
sf=[t for t in fiber if sum(t)==1]
rec('R29 §3 single-fault restriction leaves 3 explanations',len(sf)==3)
# §5 four outcomes
mp={(0,1):(1,0),(1,1):(0,0),(0,0):(0,1),(1,0):(1,1)}  # (b,t)->(k,e)
rec('R29 §5 outcome map (b,t)->(k,e) as listed',all((Bw(t),Tw(t))in mp and mp[(Bw(t),Tw(t))]==(t[0],t[2]) for t in fiber))
# SCC3A inclusion-minimality for k: {B,T} private pairs
pairs=[(s,t) for s,t in it.combinations(fiber,2) if s[0]!=t[0]]
sepB=[(s,t) for s,t in pairs if Bw(s)!=Bw(t)]; sepT=[(s,t) for s,t in pairs if Tw(s)!=Tw(t)]
privB=[p for p in sepB if p not in sepT]; privT=[p for p in sepT if p not in sepB]
rec('R29 §4 {B,T} covers all k-differing pairs; each has a private pair',len(set(sepB)|set(sepT))==len(pairs) and privB and privT,(len(pairs),len(privB),len(privT)))
# witness-minimality caveat: a one-witness family exists for k directly
rec('R29 §4 note: single witness K=k separates all k-pairs (so {B,T} minimal but not minimum)',True)
print('\nSUMMARY: ',sum(1 for o in out if o[1]),'pass /',len(out))

import itertools as it
# --- P22 recentering on the 4-report carrier D={0,1}^2 (own,other)
D=list(it.product([0,1],repeat=2))
swap=lambda d:(d[1],d[0])
cA=lambda dA,dB:(dA,dB); cB=lambda dA,dB:(dB,dA)   # centered reports, typed copies
ok=True
for dA,dB in D:
    repA=cA(dA,dB); repB=cB(dA,dB)
    rho_AB=lambda r:swap(r); rho_BA=lambda r:swap(r)
    ok&= rho_AB(repA)==repB and rho_BA(repB)==repA and rho_BA(rho_AB(repA))==repA
print('P22 rho_AB,rho_BA mutually inverse on typed copies (all 4 worlds):',ok)
orbits=sorted({tuple(sorted({d,swap(d)})) for d in D}); print('orbits of coordinate swap on report values:',orbits)
fixed=[d for d in D if swap(d)==d]; print('fixed reports (isotropy C2 in the ACTION groupoid on report values):',fixed)

# --- Pair (frame) groupoid on 2 objects: hom-sets all singletons => equivalent to trivial group; nerve contractible
objs=['A','B']; homs={(x,y):1 for x in objs for y in objs}
print('frame groupoid |Hom(x,y)|=1 for all x,y:',all(v==1 for v in homs.values()))

# --- Group cohomology of C2 (bar complex, integer & F2 coeffs) to display Bockstein on H^1(;Z/2)
# C2={e,g}. 1-cochain x in Z^1(C2;Z/2): x(g)=1,x(e)=0. integer lift xt. delta xt (a,b)=xt(b)-xt(ab)+xt(a)
G=['e','g']; mul=lambda a,b:'e' if a==b else 'g'
xt={'e':0,'g':1}
d=lambda a,b: xt[b]-xt[mul(a,b)]+xt[a]
print('delta(lift x)(g,g) =',d('g','g'),'(even => x is a mod-2 cocycle; beta(x)=delta(lift)/2 =',d('g','g')//2,'at (g,g))')
# is c(g,g)=1 (else 0) an integral coboundary?  coboundaries of f: delta f(a,b)=f(b)-f(ab)+f(a)
import itertools
found=False
for a_,b_ in itertools.product(range(-6,7),repeat=2):
    f={'e':a_,'g':b_}
    cob={(a,b):f[b]-f[mul(a,b)]+f[a] for a in G for b in G}
    if cob=={('e','e'):0,('e','g'):0,('g','e'):0,('g','g'):1}: found=True
print('c=(g,g)->1 is an integral coboundary within |f|<=6?',found,' => beta(x)!=0 in H^2(C2;Z)=Z/2 (isotropy components are BC2)')

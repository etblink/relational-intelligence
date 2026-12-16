from fractions import Fraction
from itertools import combinations

# Odd subsets of the 14 available spin blocks. The last bit is fixed by parity.
N=8192
B=[x for x in range(1<<14) if x.bit_count()%2==1]
assert len(B)==N
# Binary readout signatures, before norm-dependent rescaling of rows.
sig={b:(1,)+tuple((b>>j)&1 for j in range(13)) for b in B}
assert len(set(sig.values())|{(0,)*14})==N+1
# All 13 free-bit words occur, so evaluate affine rows at zero and basis words.
byfree={b&((1<<13)-1):b for b in B}
assert len(byfree)==N
base=byfree[0]
for j in range(13):
    v=tuple(a-b for a,b in zip(sig[byfree[1<<j]],sig[base]))
    assert v==tuple(int(k==j+1) for k in range(14))
assert sig[base]==(1,)+(0,)*13
rank=14
# An exact kernel vector, which also gives two different convex mixtures.
rectangle=[byfree[x] for x in (0,1,2,3)]
coeff=(Fraction(1,4),Fraction(-1,4),Fraction(-1,4),Fraction(1,4))
assert sum(map(abs,coeff))==1
assert all(sum(c*sig[b][j] for b,c in zip(rectangle,coeff))==0 for j in range(14))
# Individual candidate coordinate is a separating extension.
assert coeff[0]!=0
# Every coordinate admits such a rectangle with two free-bit flips.
for x in range(N):
    corners=[byfree[y] for y in (x,x^1,x^2,x^3)]
    assert len(set(corners))==4
    assert all(sum(c*sig[b][j] for b,c in zip(corners,coeff))==0 for j in range(14))
# Three binary grade-code queries discriminate exactly eight target values,
# including null, but not all transport identities.
grade={b:(b.bit_count()+1)//2 for b in B}
grade_sig={b:tuple((r>>j)&1 for j in range(3)) for b,r in grade.items()}
assert len(set(grade_sig.values())|{(0,0,0)})==8
assert all(sum(v<<j for j,v in enumerate(grade_sig[b]))==grade[b] for b in B)
# Count pool memberships for concrete triangle-normalized probes.
identity_pool_sizes=[sum(v[j] for v in sig.values()) for j in range(14)]
grade_pool_sizes=[sum(v[j] for v in grade_sig.values()) for j in range(3)]
assert identity_pool_sizes==[8192]+[4096]*13
print({'pure_hypotheses':N+1,'identity_binary_queries':14,'rank':rank,'nullity':N-rank,'coordinate_kernel_certificates':N,'grade_targets':8,'grade_binary_queries':3,'identity_pool_sizes':identity_pool_sizes,'grade_pool_sizes':grade_pool_sizes,'kernel_rectangle':rectangle})

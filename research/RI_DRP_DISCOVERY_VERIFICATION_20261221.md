# Discovery versus verification
2026-12-21. For ordered linear covector families A,B over F2^n, certificate T must be invertible and satisfy B T=A. Checking equality on basis vectors suffices by linearity. A supplied matrix can be checked with Gaussian elimination and matrix multiplication in polynomial time. Exhaustive search over all binary matrices takes 2^(n^2) candidates, but is a deliberately weak discovery baseline: this linear correspondence problem itself admits polynomial-time discovery by solving linear constraints and extending compatible bases. No intrinsic complexity separation established. Full rank families uniquely determine T when compatible; partial rank may admit multiple valid certificates, so validity does not imply uniqueness. Inconsistent target family and mutated certificate are negative controls. Executed finite JS:
```js
const X=[0,1,2,3,4,5,6,7];
const dot=(a,b)=>((a&b).toString(2).split("1").length-1)%2;
const apply=(t,x)=>(x&1?t[0]:0)^(x&2?t[1]:0)^(x&4?t[2]:0);
const candidates=X.flatMap(a=>X.flatMap(b=>X.map(c=>[a,b,c])));
function verify(t,A,B){
 if(new Set(X.map(x=>apply(t,x))).size!==8)return false;
 return A.every((a,i)=>[1,2,4].every(x=>dot(a,x)===dot(B[i],apply(t,x))));
}
const A=[1,2,4], T=[3,6,4];
const B=A.map(a=>X.find(b=>X.every(x=>dot(a,x)===dot(b,apply(T,x)))));
let attempts=0,accepted=0,wrong=0;
for(const t of candidates){attempts++;if(verify(t,A,B)){accepted++;if(t.some((v,i)=>v!==T[i]))wrong++}}
const bad=B.slice();bad[2]=bad[0];
const partial=A.slice(0,2), partialB=B.slice(0,2);
return {A,B,T,attempts,accepted,wrong,invalidTargetAccepted:candidates.filter(t=>verify(t,A,bad)).length,partialAccepted:candidates.filter(t=>verify(t,partial,partialB)).length,correctCertificate:verify(T,A,B),mutatedCertificate:verify([3,6,5],A,B)};
```
Results:
```json
{
  "A": [
    1,
    2,
    4
  ],
  "B": [
    1,
    3,
    7
  ],
  "T": [
    3,
    6,
    4
  ],
  "attempts": 512,
  "accepted": 1,
  "wrong": 0,
  "invalidTargetAccepted": 0,
  "partialAccepted": 4,
  "correctCertificate": true,
  "mutatedCertificate": false
}
```
Next: compare against constructive discovery, and investigate semantic correspondence where the mapping is not supplied as aligned covectors. Charge proposal, verification, rejected proposals and fallback costs. No model benchmark or Lean qualification.
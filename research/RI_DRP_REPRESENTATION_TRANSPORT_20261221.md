# Representation transport pilot
2026-12-21. Over F2^3, recoverability of linear target w from two linear observations A on unrestricted states is equivalent to w in row(A). For invertible T, transform states x'=Tx and covectors w'=w T^-1, A'=A T^-1; observations and target are unchanged pointwise, so recoverability is invariant. Exhaustively test all ordered two-row matrices, targets and invertible coordinate maps. Restricted feasible domain {0,3} is a negative control for unqualified use of ambient row criterion: observation bit 0 determines target bit 1 there, although target outside ambient row span. This is a finite algebraic oracle test, not a test of language-model recognition, semantic translation or novel theorem. Next test dispatch from independently supplied contracts and deliberately wrong mappings; measure recognition and verification costs.

Executable JS function body:
```js
// Exhaustive F2 structural transport pilot; vectors encoded as 3-bit integers.
const dot=(a,b)=>((a&b).toString(2).split("1").length-1)%2;
const xs=[0,1,2,3,4,5,6,7];
const maps=[];
for(const a of xs)for(const b of xs)for(const c of xs){
 const f=x=>(x&1?a:0)^(x&2?b:0)^(x&4?c:0);
 if(new Set(xs.map(f)).size===8)maps.push(f);
}
function recover(A,w,B=xs){return B.every(x=>B.every(y=>!A.every(a=>dot(a,x)===dot(a,y))||dot(w,x)===dot(w,y)))}
function row(A,w){return [0,A[0],A[1],A[0]^A[1]].includes(w)}
let checks=0,fail=0,positive=0;
for(const a of xs)for(const b of xs)for(const w of xs){
 const base=recover([a,b],w);
 if(base!==row([a,b],w))throw Error("row criterion");
 for(const f of maps){
  const transport=v=>xs.find(u=>xs.every(x=>dot(u,f(x))===dot(v,x)));
  const got=recover([transport(a),transport(b)],transport(w));
  checks++;positive+=+got;fail+=+(got!==base);
 }
}
const negative={unrestricted:recover([1,0],2),restricted:recover([1,0],2,[0,3]),rowPrediction:row([1,0],2)};
return {maps:maps.length,checks,fail,positive,negative};
```
Results:
```json
{
  "maps": 168,
  "checks": 86016,
  "fail": 0,
  "positive": 35448,
  "negative": {
    "unrestricted": false,
    "restricted": true,
    "rowPrediction": false
  }
}
```
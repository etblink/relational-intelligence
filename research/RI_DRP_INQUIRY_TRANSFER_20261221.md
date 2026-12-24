# Inquiry policy transfer
2026-12-21. Optimize ordered subset of four invariant checks on original six graph types; freeze policy and evaluate separate eight graph fixtures. Exact isomorphism oracle actually executed by exhaustive bijection search for labels; acquisition costs remain synthetic and exact fallback charged fixed 20. Self comparisons included, equal weight per unordered pair. Held-out fixtures manually selected, not random or blinded; graph-isomorphism overlap checked. Policy selection costs, actual runtime and online adaptation not measured. No model or weight updates involved; this tests external policy reuse, not learning by a language model. Held-out oracle is retrospective comparator only. Executable JS:
```js
const n=6;
const E=(s)=>s.split(" ").map(x=>[+x[0],+x[1]]);
const train=["01 12 23 34 45 50","01 12 20 34 45 53","01 12 20 34 45 53 03 14 25","03 04 05 13 14 15 23 24 25","01 02 03 14 45","01 02 03 04 05"].map(E);
const test=["01 12 23 34 45 50 02","01 12 23 34 45 50 03","01 12 23 34 45 50 04","01 02 03 14 25","01 02 03 14 15","01 12 23 34 45","01 12 20 03 34 45","01 12 20 03 14 45"].map(E);
function perms(a){return a.length?a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[v,...p])):[[]]}
const P=perms([0,1,2,3,4,5]),key=(a,b)=>Math.min(a,b)*6+Math.max(a,b);
function sig(g){const a=Array.from({length:n},()=>new Set());for(const [i,j] of g){a[i].add(j);a[j].add(i)}let seen=new Set(),c=0,t=0;for(let i=0;i<n;i++){if(!seen.has(i)){c++;let q=[i];seen.add(i);for(const v of q)for(const u of a[v])if(!seen.has(u)){seen.add(u);q.push(u)}}for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)if(a[i].has(j)&&a[j].has(k)&&a[k].has(i))t++}return [g.length,a.map(x=>x.size).sort().join(","),c,t]}
function workload(gs){return gs.flatMap((a,i)=>gs.slice(i).map(b=>{const s=new Set(b.map(e=>key(...e)));return {match:sig(a).map((v,k)=>v===sig(b)[k]),iso:a.length===b.length&&P.some(p=>a.every(([u,v])=>s.has(key(p[u],p[v]))))}}))}
const C=[1,2,3,5],V=20;
function evalPolicy(w,order){let cost=0,exact=0,errors=0;for(const p of w){let reject=false;for(const k of order){cost+=C[k];if(!p.match[k]){reject=true;break}}if(reject){errors+=+p.iso}else{cost+=V;exact++}}return {cost,exact,errors}}
function sequences(a){return [[],...a.flatMap((v,i)=>sequences(a.filter((_,j)=>i!==j)).map(p=>[v,...p]))]}
const tr=workload(train),te=workload(test),orders=sequences([0,1,2,3]);const best=w=>orders.map(o=>({order:o,...evalPolicy(w,o)})).sort((a,b)=>a.cost-b.cost)[0];
const frozen=best(tr);return {training:{pairs:tr.length,best:frozen},heldout:{pairs:te.length,isomorphic:te.filter(p=>p.iso).length,baseline:evalPolicy(te,[]),frozen:evalPolicy(te,frozen.order),full:evalPolicy(te,[0,1,2,3]),oracle:best(te),indistinguishableNegative:te.filter(p=>!p.iso&&p.match.every(Boolean)).length},overlap:test.filter(g=>train.some(h=>{const s=new Set(h.map(e=>key(...e)));return g.length===h.length&&P.some(p=>g.every(([u,v])=>s.has(key(p[u],p[v]))))})).length};
```
Results:
```json
{
  "training": {
    "pairs": 21,
    "best": {
      "order": [
        0,
        1
      ],
      "cost": 199,
      "exact": 8,
      "errors": 0
    }
  },
  "heldout": {
    "pairs": 36,
    "isomorphic": 9,
    "baseline": {
      "cost": 720,
      "exact": 36,
      "errors": 0
    },
    "frozen": {
      "cost": 286,
      "exact": 11,
      "errors": 0
    },
    "full": {
      "cost": 334,
      "exact": 9,
      "errors": 0
    },
    "oracle": {
      "order": [
        0,
        1
      ],
      "cost": 286,
      "exact": 11,
      "errors": 0
    },
    "indistinguishableNegative": 0
  },
  "overlap": 0
}
```
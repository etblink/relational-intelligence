# Unaligned graph correspondence pilot
2026-12-21. Six-vertex simple undirected graphs, no supplied vertex alignment to search. Enumerate all 720 bijections, screen by per-vertex degree, verify edge preservation plus equal edge count. Degree is a necessary invariant, not sufficient. Compare against unscreened exhaustive oracle. Positive fixtures relabel five graph types with fixed permutation; negative fixtures include equal-degree cycle vs disjoint triangles and connected cubic prism vs K3,3. Multiple valid mappings are automorphisms transported through relabeling, not necessarily ambiguity about target graph properties. No claim of novel graph algorithm, language model recognition, or wall-clock savings; exhaustive permutation generation still charged in real implementation. Next use connectedness and triangle invariants, compare incremental cost and test incomplete/noisy observations separately. Executed JS function body:
```js
const n=6;
const graphs={cycle:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0]],triangles:[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]],prism:[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[0,3],[1,4],[2,5]],bipartite:Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>[i,j+3])).flat(),tree:[[0,1],[0,2],[0,3],[1,4],[4,5]]};
const perm=[4,1,5,0,3,2];
const key=(a,b)=>Math.min(a,b)+":"+Math.max(a,b);
const relabel=(g,p)=>g.map(([a,b])=>[p[a],p[b]]);
function perms(a){return a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]))}
const P=perms([0,1,2,3,4,5]);
const degree=g=>Array.from({length:n},(_,i)=>g.filter(e=>e.includes(i)).length);
function compare(a,b){
 const da=degree(a),db=degree(b),s=new Set(b.map(e=>key(...e)));
 const screened=P.filter(p=>p.every((v,i)=>da[i]===db[v]));
 const valid=screened.filter(p=>a.length===b.length&&a.every(([i,j])=>s.has(key(p[i],p[j]))));
 const brute=P.filter(p=>a.length===b.length&&a.every(([i,j])=>s.has(key(p[i],p[j]))));
 if(valid.length!==brute.length)throw Error("screen unsound");
 return {candidates:P.length,screened:screened.length,valid:valid.length,witness:valid[0]??null};
}
return [...Object.entries(graphs).map(([name,g])=>({case:name+" relabeled",...compare(g,relabel(g,perm))})),{case:"cycle vs triangles",...compare(graphs.cycle,graphs.triangles)},{case:"prism vs bipartite",...compare(graphs.prism,graphs.bipartite)},{case:"tree vs cycle",...compare(graphs.tree,graphs.cycle)}];
```
Results:
```json
[
  {
    "case": "cycle relabeled",
    "candidates": 720,
    "screened": 720,
    "valid": 12,
    "witness": [
      0,
      3,
      2,
      4,
      1,
      5
    ]
  },
  {
    "case": "triangles relabeled",
    "candidates": 720,
    "screened": 720,
    "valid": 72,
    "witness": [
      0,
      2,
      3,
      1,
      4,
      5
    ]
  },
  {
    "case": "prism relabeled",
    "candidates": 720,
    "screened": 720,
    "valid": 12,
    "witness": [
      0,
      2,
      3,
      4,
      5,
      1
    ]
  },
  {
    "case": "bipartite relabeled",
    "candidates": 720,
    "screened": 720,
    "valid": 72,
    "witness": [
      0,
      2,
      3,
      1,
      4,
      5
    ]
  },
  {
    "case": "tree relabeled",
    "candidates": 720,
    "screened": 12,
    "valid": 2,
    "witness": [
      4,
      1,
      0,
      5,
      3,
      2
    ]
  },
  {
    "case": "cycle vs triangles",
    "candidates": 720,
    "screened": 720,
    "valid": 0,
    "witness": null
  },
  {
    "case": "prism vs bipartite",
    "candidates": 720,
    "screened": 720,
    "valid": 0,
    "witness": null
  },
  {
    "case": "tree vs cycle",
    "candidates": 720,
    "screened": 0,
    "valid": 0,
    "witness": null
  }
]
```
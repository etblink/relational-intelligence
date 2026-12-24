# Costed invariant selection
2026-12-21. Six known graph types, 21 unordered comparisons including self pairs. Invariants edge count, degree multiset, component count, triangle count. Synthetic costs 1,2,3,5; exact fallback 20. Reject on mismatch only; matching invariants never certify isomorphism. Exact fallback charged but not executed in this pilot; labels known by construction, previous graph oracle separate. Uniform comparison workload, optimized in sample, not held-out performance. Dynamic programming selects next invariant or exact fallback on surviving workload; only match/mismatch observed, mismatch terminates. Planning and signature computation not measured; costs are stipulated per comparison, no real speedup claim. Executed JS:
```js
const G={cycle:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0]],triangles:[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]],prism:[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[0,3],[1,4],[2,5]],bipartite:Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>[i,j+3])).flat(),tree:[[0,1],[0,2],[0,3],[1,4],[4,5]],star:[[0,1],[0,2],[0,3],[0,4],[0,5]]};
const names=Object.keys(G);
function signature(g){const adj=Array.from({length:6},()=>new Set());for(const [a,b] of g){adj[a].add(b);adj[b].add(a)}let seen=new Set(),components=0,tri=0;for(let i=0;i<6;i++){if(!seen.has(i)){components++;let q=[i];seen.add(i);for(const v of q)for(const u of adj[v])if(!seen.has(u)){seen.add(u);q.push(u)}}for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)if(adj[i].has(j)&&adj[j].has(k)&&adj[k].has(i))tri++}return [g.length,adj.map(s=>s.size).sort().join(","),components,tri]}
const S=names.map(n=>signature(G[n]));
const pairs=names.flatMap((a,i)=>names.slice(i).map((b,j)=>({a,b,i,j:i+j})));
const orders=[[0,1,2,3],[3,2,1,0],[0,2,3,1]];
const costs=[1,2,3,5],exact=20;
function run(order){let total=0,exactCalls=0;for(const p of pairs){let rejected=false;for(const k of order){total+=costs[k];if(S[p.i][k]!==S[p.j][k]){rejected=true;break}}if(!rejected){total+=exact;exactCalls++}}return {order,total,exactCalls}}
function perms(a){return a.length?a.flatMap((v,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[v,...p])):[[]]}
const all=perms([0,1,2,3]).map(run).sort((a,b)=>a.total-b.total);
const memo=new Map();
function opt(ids,remaining){const key=ids.join(",")+"|"+remaining.join(",");if(memo.has(key))return memo.get(key);let best={total:ids.length*exact,action:"exact"};for(const k of remaining){const survivors=ids.filter(i=>S[pairs[i].i][k]===S[pairs[i].j][k]);const v=ids.length*costs[k]+opt(survivors,remaining.filter(x=>x!==k)).total;if(v<best.total)best={total:v,action:k}}memo.set(key,best);return best}
return {names,signatures:S,pairs:pairs.length,costs,exact,baseline:pairs.length*exact,orders:orders.map(run),bestFullOrder:all[0],optimalWithFallback:opt(pairs.map((_,i)=>i),[0,1,2,3]),optimalPath:(()=>{let ids=pairs.map((_,i)=>i),r=[0,1,2,3],out=[];while(true){let a=opt(ids,r).action;out.push({remainingPairs:ids.length,action:a});if(a==="exact")return out;ids=ids.filter(i=>S[pairs[i].i][a]===S[pairs[i].j][a]);r=r.filter(k=>k!==a)}})()};
```
Results:
```json
{
  "names": [
    "cycle",
    "triangles",
    "prism",
    "bipartite",
    "tree",
    "star"
  ],
  "signatures": [
    [
      6,
      "2,2,2,2,2,2",
      1,
      0
    ],
    [
      6,
      "2,2,2,2,2,2",
      2,
      2
    ],
    [
      9,
      "3,3,3,3,3,3",
      1,
      2
    ],
    [
      9,
      "3,3,3,3,3,3",
      1,
      0
    ],
    [
      5,
      "1,1,1,2,2,3",
      1,
      0
    ],
    [
      5,
      "1,1,1,1,1,5",
      1,
      0
    ]
  ],
  "pairs": 21,
  "costs": [
    1,
    2,
    3,
    5
  ],
  "exact": 20,
  "baseline": 420,
  "orders": [
    {
      "order": [
        0,
        1,
        2,
        3
      ],
      "total": 218,
      "exactCalls": 6
    },
    {
      "order": [
        3,
        2,
        1,
        0
      ],
      "total": 294,
      "exactCalls": 6
    },
    {
      "order": [
        0,
        2,
        3,
        1
      ],
      "total": 222,
      "exactCalls": 6
    }
  ],
  "bestFullOrder": {
    "order": [
      0,
      1,
      3,
      2
    ],
    "total": 217,
    "exactCalls": 6
  },
  "optimalWithFallback": {
    "total": 199,
    "action": 0
  },
  "optimalPath": [
    {
      "remainingPairs": 21,
      "action": 0
    },
    {
      "remainingPairs": 9,
      "action": 1
    },
    {
      "remainingPairs": 8,
      "action": "exact"
    }
  ]
}
```
Next test held-out graphs and indistinguishable signatures, measure actual operation counts and compare to established refinement algorithms. A mismatch certificate is scoped to exact graph semantics.
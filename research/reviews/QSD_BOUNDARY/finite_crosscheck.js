// QSD consolidation: bounded same-author cross-check, not LAB-0 or independent review.
function audit(){
 const subsets=xs=>Array.from({length:2**xs.length},(_,m)=>xs.filter((_,i)=>m&(1<<i)));
 const equal=(a,b)=>a.size===b.size&&[...a].every(x=>b.has(x));
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 let closureCases=0,roundChecks=0,leastChecks=0,coverageCases=0,deletionChecks=0,targetCases=0;
 const V=[0,1], ss=subsets(V), rules=ss.flatMap(p=>V.map(t=>({p,t})));
 for(const R of subsets(rules))for(const seed of ss){
   closureCases++;
   const oracle=new Set(ss.filter(X=>seed.every(s=>X.includes(s))&&R.every(r=>!r.p.every(p=>X.includes(p))||X.includes(r.t))).reduce((a,b)=>a.filter(x=>b.includes(x)),V));
   let S=new Set(seed), bits=V.map(x=>seed.includes(x));
   for(let k=0;k<=3;k++){
     assert(equal(S,new Set(V.filter(x=>bits[x]))),"closure mismatch");roundChecks++;
     if(k===V.length-seed.length){assert(equal(S,oracle),"least closure mismatch");leastChecks++;}
     S=new Set([...S,...R.filter(r=>r.p.every(p=>S.has(p))).map(r=>r.t)]);
     bits=V.map(a=>bits[a]||R.some(r=>r.t===a&&r.p.every(p=>bits[p])));
   }
 }
 const B=[0,1,2], pairs=[[0,1],[0,2],[1,2]], maps=Array.from({length:8},(_,m)=>B.map(x=>(m>>x)&1));
 const sep=(w,p)=>maps[w][p[0]]!==maps[w][p[1]];
 const residue=(W,R)=>R.filter(p=>W.every(w=>!sep(w,p)));
 for(const W of subsets(maps.map((_,i)=>i))){
   for(const R of subsets(pairs)){
     coverageCases++;
     const covered=new Set(W.flatMap(w=>R.filter(p=>sep(w,p))));
     const qsdResidue=residue(W,R);
     assert(qsdResidue.length===R.length-covered.size && qsdResidue.every(p=>!covered.has(p)),"residue mismatch");
     if(covered.size===R.length)for(const i of W){
       deletionChecks++;
       const after=new Set(W.filter(w=>w!==i).flatMap(w=>R.filter(p=>sep(w,p))));
       const privatePair=R.some(p=>sep(i,p)&&W.every(w=>w===i||!sep(w,p)));
       assert((after.size!==R.length)===privatePair,"private-pair mismatch");
     }
   }
   for(const target of maps){
     targetCases++;
     const cells=new Map();
     for(const b of B){const key=W.map(i=>maps[i][b]).join("");if(!cells.has(key))cells.set(key,new Set());cells.get(key).add(target[b]);}
     const identified=[...cells.values()].every(s=>s.size===1);
     assert(identified===(residue(W,pairs.filter(([b,c])=>target[b]!==target[c])).length===0),"identification mismatch");
   }
 }
 return {closureCases,roundChecks,leastChecks,coverageCases,deletionChecks,targetCases,passed:true};
}
console.log(JSON.stringify(audit(),null,2));

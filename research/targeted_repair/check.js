"use strict";
function run() {
  const range=n=>Array.from({length:n},(_,i)=>i);
  const pop=m=>range(4).filter(k=>m&(1<<k)).length;
  const assert=(p,s)=>{if(!p)throw Error(s)};
  const value=(s,k)=>(s>>k)&1;
  const burden=k=>Number(k<2);
  const good=(s,r)=>[0,1].every(i=>value(s,i)!==value(r,0)||value(s,i+2)!==value(r,1));
  const cmp=(a,b)=>a.net-b.net||b.q-a.q;
  const permutations=a=>a.length?a.flatMap((k,i)=>permutations(a.filter((_,j)=>j!==i)).map(p=>[k,...p])):[[]];
  const cases=[];
  let subsetChecks=0,privateChecks=0,exactChecks=0,objectiveChecks=0,robust=0,nonKexample=null;
  const exact={cases:0,worlds:0,fullQueries:0,fullBurden:0,targetQueries:0,targetBurden:0,good:0,Ksizes:[0,0,0],feasible:[0,0,0]};
  const summary=range(3).flatMap(cap=>[2,4,8].map(b=>({cap,reward:b,optimal:{},greedy:{},bestFixed:{},Konly:{},full:{}})));
  function add(o,m){for(const k of ["hits","negative","open","queries","burden","net"])o[k]=(o[k]||0)+m[k]}
  for(let s=0;s<16;s++)for(let r=0;r<4;r++){
    if(!good(s,r))continue;
    const current=[s,...range(4).map(k=>s^(1<<k))];
    const K=range(4).reduce((m,k)=>m|(!good(current[k+1],r)?1<<k:0),0);
    const g=current.reduce((m,t,i)=>m|(good(t,r)?1<<i:0),0);
    // Baseline and each bad singleton differ only at the named critical cell.
    for(let k=0;k<4;k++)if(K&(1<<k)){
      assert(good(s,r)&&!good(current[k+1],r)&&(s^current[k+1])===(1<<k),"private pair");privateChecks++;
    }
    for(let S=0;S<16;S++){
      const separated=current.every(a=>current.every(b=>good(a,r)===good(b,r)||((a^b)&S)!==0));
      assert(separated===((S&K)===K),"uniform good/bad coverage");subsetChecks++;
    }
    if(!K)robust++;
    exact.cases++;exact.worlds+=5;exact.fullQueries+=20;exact.fullBurden+=10;exact.good+=current.filter(t=>good(t,r)).length;exact.Ksizes[pop(K)]++;
    for(let cap=0;cap<3;cap++)if(pop(K&3)<=cap)exact.feasible[cap]++;
    const ks=range(4).filter(k=>K&(1<<k)).sort((a,b)=>burden(a)-burden(b)||a-b);
    // Exact target-only policy: on critical flip, negative; otherwise check all K.
    for(let i=0;i<5;i++){
      let q=0,d=0,bad=false;
      for(const k of ks){q++;d+=burden(k);if(value(current[i],k)!==value(s,k)){bad=true;break}}
      assert(bad===!good(current[i],r),"exact K classification");exactChecks++;
      exact.targetQueries+=q;exact.targetBurden+=d;
    }
    if(!nonKexample&&K!==0&&(K&3)===K){
      const k=range(4).find(k=>k>=2&&!(K&(1<<k)));
      if(k!==undefined)nonKexample={old:s,report:r,K,queriedCell:k,changed:current[k+1],oldGood:good(s,r),currentGood:good(current[k+1],r)};
    }
    const maskFor=k=>current.reduce((m,t,i)=>m|(value(t,k)?1<<i:0),0);
    const masks=range(4).map(maskFor);
    const n=m=>range(5).filter(i=>m&(1<<i)).length;
    // Finite recursion, aggregate gain over candidates. One-bit query.
    function solve(b,cap,allowed=15,mode="optimal",order=[]){
      const memo=new Map();
      function rec(S,left,avail){
        if(!S)return {net:0,q:0,t:[-1]};
        if((S&g)===S)return {net:b*n(S),q:0,t:[-1]};
        if(!(S&g))return {net:0,q:0,t:[-1]};
        const key=[S,left,avail].join("/");
        if(memo.has(key))return memo.get(key);
        let best={net:0,q:0,t:[-1]},bestImmediate=0;
        let choices=range(4).filter(k=>avail&(1<<k));
        if(mode==="fixed")choices=order.filter(k=>avail&(1<<k)).slice(0,1);
        for(const k of choices){
          if(burden(k)>left)continue;
          const L=S&~masks[k],R=S&masks[k];
          const immediate=b*((L&g)===L?n(L):0)+b*((R&g)===R?n(R):0)-n(S);
          if(mode==="greedy"&&immediate<=bestImmediate)continue;
          const a=rec(L,left-burden(k),avail&~(1<<k)),z=rec(R,left-burden(k),avail&~(1<<k));
          const cand={net:a.net+z.net-n(S),q:a.q+z.q+n(S),t:[k,a.t,z.t]};
          if(mode==="greedy"||cmp(cand,best)>0){best=cand;bestImmediate=immediate;}
        }
        memo.set(key,best);return best;
      }
      return rec(31,cap,allowed);
    }
    // Reference uses explicit signature sets; no bitmask recurrence or candidate tree.
    function reference(T,left,remaining,b){
      if(!T.length)return [0,0];
      if(T.every(t=>good(t,r)))return [b*T.length,0];
      if(T.every(t=>!good(t,r)))return [0,0];
      let best=[0,0];
      for(const k of remaining){
        if(burden(k)>left)continue;
        const rem=remaining.filter(j=>j!==k);
        const a=reference(T.filter(t=>!value(t,k)),left-burden(k),rem,b);
        const z=reference(T.filter(t=>value(t,k)),left-burden(k),rem,b);
        const c=[a[0]+z[0]-T.length,a[1]+z[1]+T.length];
        if(c[0]>best[0]||(c[0]===best[0]&&c[1]<best[1]))best=c;
      }
      return best;
    }
    function replay(t,b,cap){
      const out={hits:0,negative:0,open:0,queries:0,burden:0,net:0};
      for(const actual of current){
        let S=current.slice(),node=t,seen=0,d=0,q=0;
        while(node[0]>=0){
          const k=node[0];assert(!(seen&(1<<k)),"repeat");seen|=1<<k;
          q++;d+=burden(k);assert(d<=cap,"cap");
          S=S.filter(u=>value(u,k)===value(actual,k));node=node[1+value(actual,k)];
        }
        if(S.every(u=>good(u,r))){assert(good(actual,r),"false positive");out.hits++}
        else if(S.every(u=>!good(u,r))){assert(!good(actual,r),"false negative");out.negative++}
        else out.open++;
        out.queries+=q;out.burden+=d;
      }
      out.net=b*out.hits-out.queries;return out;
    }
    for(const row of summary){
      const {cap,reward:b}=row;
      const opt=solve(b,cap);
      const check=reference(current,cap,range(4),b);
      assert(opt.net===check[0]&&opt.q===check[1],"reference mismatch");objectiveChecks++;
      const gre=solve(b,cap,15,"greedy"),ko=solve(b,cap,K);
      let fixed={net:0,q:0,t:[-1]};
      // All permitted fixed sequences (early stopping or stop with uncertainty).
      for(let subset=0;subset<16;subset++)if(pop(subset&3)<=cap)
        for(const order of permutations(range(4).filter(k=>subset&(1<<k)))){
          const p=solve(b,cap,subset,"fixed",order);
          if(cmp(p,fixed)>0)fixed=p;
        }
      for(const [name,sol] of [["optimal",opt],["greedy",gre],["bestFixed",fixed],["Konly",ko]]){
        const m=replay(sol.t,b,cap);assert(m.net===sol.net&&m.queries===sol.q,"replay");
        assert(cmp(opt,sol)>=0||name==="greedy","opt dominates");
        add(row[name],m);
      }
      if(cap===2)add(row.full,{hits:n(g),negative:5-n(g),open:0,queries:20,burden:10,net:b*n(g)-20});
    }
    cases.push({old:s,report:r,K,goodCount:n(g)});
  }
  assert(exact.cases===36&&robust===4,"source prior");
  assert(nonKexample!==null,"non-K control");
  return {cases,robust,subsetChecks,privateChecks,exactChecks,objectiveChecks,exact,nonKexample,summary};
}
console.log(JSON.stringify(run(),null,2));

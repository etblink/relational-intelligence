// Independent Project Lead bounded cross-check, no audit or native code imports.
// Three abstract belief states, two action IDs each. 0 mask = unavailable,
// nonzero mask = all possible successor states. Goal exactly state 0.
// Includes games not realized by the particular two-world deterministic model.
function check(){
 let games=0,comparisons=0,firstActionChecks=0,maxRank=0,blocked=0;
 for(let code=0;code<8**6;code++){
  let n=code;const actions=Array.from({length:3},()=>Array.from({length:2},()=>{const m=n%8;n=Math.floor(n/8);return m;}));
  const memo=new Map();
  function can(s,k){
   if(s===0)return true;
   if(k===0)return false;
   const key=3*k+s;if(memo.has(key))return memo.get(key);
   let good=false;
   for(const mask of actions[s]){
    if(!mask)continue;
    let ok=true;for(let t=0;t<3;t++)if((mask>>t&1)&&!can(t,k-1)){ok=false;break;}
    if(ok){good=true;break;}
   }
   memo.set(key,good);return good;
  }
  let reached=1;const rank=[0,-1,-1],first=[[],[],[]];
  for(let k=0;k<=3;k++){
   for(let s=0;s<3;s++){
    if(Boolean(reached>>s&1)!==can(s,k))throw Error("membership mismatch");
    comparisons++;
   }
   let next=reached;
   for(let s=1;s<3;s++)if(!(reached>>s&1)){
    const ids=actions[s].map((m,i)=>m!==0&&(m&reached)===m?i:-1).filter(i=>i>=0);
    if(ids.length){next|=1<<s;rank[s]=k+1;first[s]=ids;}
   }
   if(k===2&&next!==reached)throw Error("bound violated");
   reached=next;
  }
  for(let s=1;s<3;s++){
   const k=[1,2,3].find(k=>can(s,k))??-1;
   if(k!==rank[s])throw Error("rank mismatch");
   maxRank=Math.max(maxRank,k);
   if(k<0){blocked++;continue;}
   const expected=[];
   for(let i=0;i<2;i++){
    const m=actions[s][i];if(!m)continue;
    if([0,1,2].filter(t=>m>>t&1).every(t=>can(t,k-1)))expected.push(i);
   }
   if(JSON.stringify(expected)!==JSON.stringify(first[s]))throw Error("first action mismatch");
   firstActionChecks++;
  }
  games++;
 }
 // Four-state location example, static observations; exact partitions.
 const queries=[[1,2],[1,2],[1,3],[1]];
 function depth(b){
  if(b.length<=1)return 0;
  let best=Infinity;
  for(const q of queries){const x=b.filter(v=>q.includes(v)),y=b.filter(v=>!q.includes(v));if(!x.length||!y.length)continue;best=Math.min(best,1+Math.max(depth(x),depth(y)));}
  return best;
 }
 const b=[1,2,3,4],qcost=queries.map(q=>1+Math.max(depth(b.filter(v=>q.includes(v))),depth(b.filter(v=>!q.includes(v)))));
 if(JSON.stringify(qcost)!=="[2,2,2,3]")throw Error("four-location mismatch");
 return {games,comparisons,firstActionChecks,maxRank,unwinningNongoalStates:blocked,fourLocationCosts:qcost};
}
console.log(JSON.stringify(check()));

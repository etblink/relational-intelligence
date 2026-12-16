function study(){
 const n=5,pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const partitions=[];function gen(p){if(p.length===n){partitions.push(p);return}for(let k=0;k<=Math.max(...p)+1;k++)gen([...p,k])}gen([0]);
 const pm=p=>pairs.reduce((m,[i,j],k)=>m|((p[i]===p[j]?1:0)<<k),0);
 const worlds=[];for(const p of partitions){const k=Math.max(...p)+1;for(let l=0;l<2;l++)for(let bad=-1;bad<k;bad++){const r=p.map(g=>l^+(g===bad));worlds.push({p,mask:pm(p),l,r:r.join("")})}}
 const refs=[];for(let m=0;m<1<<pairs.length;m++){
   const eq=(i,j)=>i===j||!!(m&(1<<pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j))));
   let ok=true;for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)if(eq(i,j)&&eq(j,k)&&!eq(i,k))ok=false;
   if(ok)refs.push({m,groups:Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j).find(j=>eq(i,j)))});
 }
 if(refs.length!==52||partitions.length!==52)throw Error("partition census");
 const vals=ws=>[...new Set(ws.map(w=>w.l))].sort().join("");
 const split=(ws,j)=>[ws.filter(w=>!(w.mask&(1<<j))),ws.filter(w=>w.mask&(1<<j))];
 const ref=(r,asked)=>{let out=new Set();for(const {m,groups} of refs){
   if(asked.some(([j,b])=>!!(m&(1<<j))!==b))continue;
   if(pairs.some(([i,j])=>groups[i]===groups[j]&&r[i]!==r[j]))continue;
   for(let l=0;l<2;l++)if(new Set(groups.filter((_,i)=>+r[i]!==l)).size<=1)out.add(l)
 }return [...out].sort().join("")};
 const by=new Map();for(const w of worlds){if(!by.has(w.r))by.set(w.r,[]);by.get(w.r).push(w)}
 for(const w of worlds)w.full=vals(by.get(w.r).filter(z=>z.mask===w.mask));
 const done=ws=>vals(ws).length===1||ws.every(w=>w.full.length>1);
 const memo=new Map();let states=0;
 function opt(ws){if(done(ws))return {cost:0,j:-1};const key=ws.map(w=>w.id).join(",");if(memo.has(key))return memo.get(key);states++;
   let best={cost:Infinity,j:-1};for(let j=0;j<pairs.length;j++){const [a,b]=split(ws,j);if(!a.length||!b.length)continue;const cost=ws.length+opt(a).cost+opt(b).cost;if(cost<best.cost)best={cost,j}}
   if(best.j<0)throw Error("no informative query");memo.set(key,best);return best}
 worlds.forEach((w,i)=>w.id=i);
 const totals=Object.fromEntries(["majority","none","fixed","greedy","optimal","full"].map(k=>[k,{right:0,wrong:0,open:0,queries:0,partitionIdentified:0,settledWithoutFullPartition:0,worstQueries:0}]));
 let checks=0,truthChecks=0,oracleChecks=0;const examples={};
 function tally(k,a,w,c,ws){const t=totals[k];if(a.length>1)t.open++;else if(+a===w.l)t.right++;else t.wrong++;t.queries+=c;t.worstQueries=Math.max(t.worstQueries,c);
  if(new Set(ws.map(z=>z.mask)).size===1)t.partitionIdentified++;else if(a.length===1&&+a===w.l)t.settledWithoutFullPartition++;
 }
 function run(w,k){let ws=by.get(w.r),asked=[];
   while(!done(ws)){
     const choices=pairs.map((_,j)=>({j,ab:split(ws,j)})).filter(x=>x.ab.every(a=>a.length));
     let j;
     if(k==="fixed")j=choices[0].j;
     else if(k==="optimal")j=opt(ws).j;
     else {choices.sort((x,y)=>{const gain=z=>z.ab.reduce((s,a)=>s+(vals(a).length===1?a.length:0),0);const bal=z=>Math.min(...z.ab.map(a=>a.length));return gain(y)-gain(x)||bal(y)-bal(x)||x.j-y.j});j=choices[0].j}
     const b=!!(w.mask&(1<<j));asked.push([j,b]);ws=ws.filter(z=>!!(z.mask&(1<<j))===b);
     if(!ws.includes(w))throw Error("true world lost");truthChecks++;
     if(vals(ws)!==ref(w.r,asked))throw Error("literal mismatch");checks++;
   }
   const a=vals(ws);if(a!==w.full)throw Error("complete-origin mismatch");oracleChecks++;
   tally(k,a,w,asked.length,ws);return {a,asked:asked.map(([j,b])=>[pairs[j],b]),partitions:new Set(ws.map(z=>z.mask)).size};
 }
 for(const w of worlds){
   const ws=by.get(w.r),a=vals(ws),maj=w.r.split("1").length-1>=3?"1":"0";
   if(a!==ref(w.r,[]))throw Error("initial mismatch");checks++;
   if(!a.includes(String(w.l)))throw Error("initial loss");
   const fw=ws.filter(z=>z.mask===w.mask);
   if(w.full!==ref(w.r,pairs.map((_,j)=>[j,!!(w.mask&(1<<j))])))throw Error("full ref mismatch");checks++;
   tally("majority",maj,w,0,ws);tally("none",a,w,0,ws);tally("full",w.full,w,0,fw);
   const f=run(w,"fixed"),g=run(w,"greedy"),o=run(w,"optimal");
   if(!examples.duplicateMajority&&maj!==String(w.l)&&w.full===String(w.l))examples.duplicateMajority={reports:w.r,partition:w.p,truth:w.l,majority:maj,optimal:o};
   if(!examples.partial&&o.a.length===1&&o.partitions>1)examples.partial={reports:w.r,partition:w.p,truth:w.l,optimal:o};
 }
 if([...by.values()].reduce((s,ws)=>s+opt(ws).cost,0)!==totals.optimal.queries)throw Error("Bellman mismatch");
 const controls={incompatible:ref("00111",pairs.map((_,j)=>[j,false])),falseOrigin:ref("00000",[[0,false]]),singleOrigin:ref("00000",pairs.map((_,j)=>[j,true])),unavailable:ref("00111",[])};
 if(controls.incompatible!==""||controls.falseOrigin!=="0"||controls.singleOrigin!=="01"||controls.unavailable!=="01")throw Error("control mismatch");
 return {partitions:partitions.length,worlds:worlds.length,visiblePatterns:by.size,totals,checks,truthChecks,oracleChecks,plannerStates:states,examples,controls};
}
console.log(JSON.stringify(study(), null, 2));

function study(){
 const bits=n=>n.toString(2).padStart(4,"0"),pop=n=>n.toString(2).split("1").length-1;
 const q=p=>p>>3, names=["cap","none","fixed1","fixed2","guided1","guided2","unavailable","knownVersion"];
 const totals=Object.fromEntries(names.map(n=>[n,{right:0,open:0,wrong:0,inconsistent:0,queries:0,impossibleYes:0,oldRight:0,freshRight:0,freshCopyRight:0,oldOpen:0,freshOpen:0}]));
 const counts={cases:0,old:0,fresh:0,freshCopy:0,referenceChecks:0,truthChecks:0,historyChecks:0,pairedCoverageChecks:0,strictQuerySavings:0,oneQueryRescue:0};
 function majority(rows){let p=0;for(const bit of [8,4,2,1])if(rows.filter(r=>r&bit).length>=2)p|=bit;return p}
 function intake(history,xyz){
   const profiles=[majority(history.slice(0,3)),majority(history.slice(3))];
   const errors=history.reduce((s,p,i)=>s+pop(p^profiles[i<3?0:1]),0);
   const remaining=1-errors;
   const possible=p=>pop((p&7)^xyz)<=remaining;
   return {profiles,worlds:[...profiles.map((p,v)=>({v,p})).filter(w=>possible(w.p)),...Array.from({length:16},(_,p)=>({v:2,p})).filter(w=>possible(w.p))]};
 }
 const answer=worlds=>[...new Set(worlds.map(w=>q(w.p)))].sort();
 const refine=(worlds,i,yes)=>worlds.filter(w=>(w.v===i)===yes);
 const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 function literal(history,xyz,replies){
   let out=new Set(),hx=history.map(bits),tx=bits(xyz).slice(1);
   const diff=(a,b)=>[...a].filter((c,i)=>c!==b[i]).length;
   for(let a=0;a<16;a++)for(let b=0;b<16;b++){
     let h=hx.reduce((s,r,i)=>s+diff(r,bits(i<3?a:b)),0);if(h>1)continue;
     for(const [v,p] of [[0,a],[1,b],...Array.from({length:16},(_,j)=>[2,j])]){
       if(replies.some(([i,y])=>(v===i)!==y))continue;
       if(h+diff(tx,bits(p).slice(1))<=1)out.add(q(p));
     }
   }
   return [...out].sort();
 }
 function check(w,v,p){if(!w.some(x=>x.v===v&&x.p===p))throw Error("true world lost");counts.truthChecks++}
 function policy(initial,v,p,budget,guided,reference,history,xyz){
   let w=initial.slice(),asked=[],impossible=0;
   while(asked.length<budget&&answer(w).length>1){
     const eligible=[0,1].filter(i=>!asked.some(([j])=>j===i));
     const viable=eligible.filter(i=>w.some(x=>x.v===i));if(!viable.length)break;
     const i=guided?viable[0]:eligible[0],yes=v===i;
     if(!viable.includes(i))impossible++;
     asked.push([i,yes]);w=refine(w,i,yes);check(w,v,p);
     if(reference){if(!same(answer(w),literal(history,xyz,asked)))throw Error("reference mismatch");counts.referenceChecks++}
   }
   return {values:answer(w),queries:asked.length,impossible,asked};
 }
 function tally(name,result,v,p,copy){
   const t=totals[name],a=result.values,truth=q(p);
   t.queries+=result.queries||0;t.impossibleYes+=result.impossible||0;
   if(!a.length)t.inconsistent++;
   else if(a.length>1){t.open++;t[v===2?"freshOpen":"oldOpen"]++}
   else if(a[0]===truth){t.right++;t[v===2?"freshRight":"oldRight"]++;if(copy)t.freshCopyRight++}
   else t.wrong++;
   if(name!=="cap"&&(!a.includes(truth)))throw Error("soundness failure "+name);
 }
 let examples={};
 for(let a=0;a<16;a++)for(let b=a+1;b<16;b++){
   const clean=[a,a,a,b,b,b];
   for(const [v,p] of [[0,a],[1,b],...Array.from({length:16},(_,j)=>[2,j])])for(let flip=-1;flip<27;flip++){
     let h=clean.slice(),xyz=p&7;
     if(flip>=0&&flip<24)h[Math.floor(flip/4)]^=1<<(3-flip%4);
     if(flip>=24)xyz^=1<<(26-flip);
     counts.cases++;counts[v===2?"fresh":"old"]++;
     const copy=v===2&&(p===a||p===b);if(copy)counts.freshCopy++;
     const {profiles,worlds}=intake(h,xyz);
     if(!same(profiles,[a,b]))throw Error("history changed");counts.historyChecks++;
     check(worlds,v,p);
     const ref=counts.cases%127===0|| (a===0&&b===8&&flip===-1);
     if(ref){if(!same(answer(worlds),literal(h,xyz,[])))throw Error("initial reference mismatch");counts.referenceChecks++}
     const cap={values:answer(worlds.filter(w=>w.v!==2))},none={values:answer(worlds)};
     const f1=policy(worlds,v,p,1,false,ref,h,xyz),f2=policy(worlds,v,p,2,false,ref,h,xyz),g1=policy(worlds,v,p,1,true,ref,h,xyz),g2=policy(worlds,v,p,2,true,ref,h,xyz);
     const known={values:answer(worlds.filter(w=>w.v===v))};
     for(const [n,r] of Object.entries({cap,none,fixed1:f1,fixed2:f2,guided1:g1,guided2:g2,unavailable:none,knownVersion:known}))tally(n,r,v,p,copy);
     if(!same(f2.values,g2.values)||!same(g2.values,known.values))throw Error("coverage mismatch");counts.pairedCoverageChecks++;
     if(g2.queries>f2.queries)throw Error("guided cost increased");
     if(g2.queries<f2.queries)counts.strictQuerySavings++;
     if(g1.values.length===1&&f1.values.length>1)counts.oneQueryRescue++;
     if(v===2&&(g2.values.length!==2||known.values.length!==2))throw Error("fresh certainty");
     if(!examples.capWrong&&cap.values.length===1&&cap.values[0]!==q(p))examples.capWrong={history:h.map(bits),target:"?"+bits(xyz).slice(1),version:v,truth:q(p),cap,guided:g2};
     if(!examples.skip&&g1.values.length===1&&f1.values.length>1)examples.skip={history:h.map(bits),target:"?"+bits(xyz).slice(1),version:v,truth:q(p),fixed:f1,guided:g1};
     if(!examples.freshCopy&&copy&&flip===-1)examples.freshCopy={history:h.map(bits),target:"?"+bits(xyz).slice(1),truth:q(p),cap,guided:g2};
   }
 }
 // Deliberately violate reliable identity oracle, not part of the census.
 const w=intake([0,0,0,8,8,8],0).worlds;
 const wrongPositive={history:["0000","0000","0000","1000","1000","1000"],target:"?000",trueFreshProfile:"1000",falseReply:[0,true],result:answer(refine(w,0,true)),truth:1};
 if(!same(wrongPositive.result,[0]))throw Error("negative control");
 return {counts,totals,examples,wrongPositive};
}
console.log(JSON.stringify(study(), null, 2));

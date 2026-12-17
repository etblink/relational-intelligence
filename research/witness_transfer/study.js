function study(){
 const range=(lo,hi)=>Array.from({length:hi-lo+1},(_,i)=>lo+i);
 const hypotheses=range(-1,1).flatMap(a=>range(-1,1).map(b=>({a,b,target:a===0&&b===0?"gain_only":"cross_talk"})));
 const probes=range(-10,10).flatMap(u=>range(-10,10).filter(v=>u*u+v*v<=100).map(v=>[u,v]));
 const response=(h,p)=>h.a*p[0]+h.b*p[1];
 const defects=hypotheses.flatMap((h,i)=>hypotheses.slice(i+1).filter(g=>g.target!==h.target).map(g=>[h,g]));
 const differences=probes.map(p=>defects.map(([h,g])=>Math.abs(response(h,p)-response(g,p))));
 const margins=differences.map(ds=>Math.min(...ds));
 const best=Math.max(...margins),bestIndices=margins.map((m,i)=>m===best?i:-1).filter(i=>i>=0);
 const pairMargins=[];let bestPair=-1,bestPairIndices=null;
 for(let i=0;i<probes.length;i++)for(let j=i+1;j<probes.length;j++){
  const m=Math.min(...differences[i].map((d,k)=>Math.max(d,differences[j][k])));
  pairMargins.push([i,j,m]);
  if(m>bestPair){bestPair=m;bestPairIndices=[i,j]}
 }
 let singleChecks=0,pairChecks=0,failedSingleWitnesses=0;
 const outcomes=[];
 for(const radius of [0,1,2,3,5]){
  const threshold=2*radius;
  const masks=differences.map(ds=>ds.reduce((mask,d,k)=>mask|(d>threshold?1<<k:0),0));
  const full=(1<<defects.length)-1;
  let one=0,two=0;let firstSingle=null,firstPair=null;
  // Literal reference: the interval for the zero row is [-radius,radius].
  // Compare with each alternative's interval using endpoint intersections.
  function collision(pIndices,h){
   return pIndices.every(i=>{
    const center=response(h,probes[i]);
    return Math.max(-radius,center-radius)<=Math.min(radius,center+radius)
   });
  }
  const alternatives=hypotheses.filter(h=>h.target==="cross_talk");
  for(let i=0;i<probes.length;i++){
   const blind=alternatives.find(h=>collision([i],h));
   if((masks[i]===full)!==!blind)throw Error("single reference mismatch");
   singleChecks++;
   if(blind)failedSingleWitnesses++;
   else {one++;if(firstSingle===null)firstSingle=probes[i]}
  }
  for(const [i,j,m] of pairMargins){
   const covered=(masks[i]|masks[j])===full;
   const literal=!alternatives.some(h=>collision([i,j],h));
   if(covered!==literal||covered!==(m>threshold))throw Error("pair reference mismatch");
   pairChecks++;
   if(covered){two++;if(firstPair===null)firstPair=[probes[i],probes[j]]}
  }
  const fixed=[[10,0],[0,10]].map(p=>probes.findIndex(q=>q[0]===p[0]&&q[1]===p[1]));
  outcomes.push({eta:radius+"/40",one,two,minQueries:one?1:two?2:null,firstSingle,firstPair,
   bestSingleRobust:best>threshold,bestPairRobust:bestPair>threshold,
   fixedAxesRobust:(masks[fixed[0]]|masks[fixed[1]])===full});
 }
 // Continuous broadened family: for each proposed preparation p,
 // construct perpendicular coefficients (a,b)=(-v,u)/40, nonzero.
 // Bound squared transverse magnitude by 100/1600 <= 1/4.
 let continuousBlindChecks=0;
 for(const [u,v] of probes){
   const [a,b]=u===0&&v===0?[1,0]:[-v,u];
   if(a===0&&b===0||a*a+b*b>400||a*u+b*v!==0)throw Error("perpendicular control");
   continuousBlindChecks++;
 }
 const equalityProbe=probes[bestIndices[0]],equalityAlt=defects.find(([h,g])=>Math.abs(response(h,equalityProbe)-response(g,equalityProbe))===best);
 const alt=equalityAlt.find(h=>h.target==="cross_talk"),center=response(alt,equalityProbe);
 const equalityControl={probe:equalityProbe,alt:[alt.a,alt.b],scaledCenter:center,scaledRadius:best/2,commonScaledReply:center/2};
 if(best!==4||bestPair!==10||outcomes.map(x=>x.minQueries).join(",")!=="1,1,2,2,")throw Error("planned boundary differs");
 return {hypotheses:hypotheses.length,probes:probes.length,defects:defects.length,pairs:pairMargins.length,
   bestSingleGapScaled:best,bestSingleProbes:bestIndices.map(i=>probes[i]),bestPairGapScaled:bestPair,bestPair:bestPairIndices.map(i=>probes[i]),outcomes,
   singleChecks,pairChecks,failedSingleWitnesses,continuousBlindChecks,equalityControl};
}
console.log(JSON.stringify(study(),null,2));

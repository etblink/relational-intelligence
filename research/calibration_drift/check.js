"use strict";
function run() {
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const range=n=>Array.from({length:n},(_,i)=>i);
  const pop=x=>{let n=0;while(x){n+=x&1;x>>>=1}return n};
  const member=x=>{const r=new Set([0,4,8,12].map(i=>(x>>i)&15)).size,c=new Set(range(4).map(i=>(x>>i)&0x1111)).size;return Math.min(r,c)<=2&&Math.max(r,c)<=3};
  const pair=x=>2*((x>>8)&1)+((x>>11)&1);
  const tables=range(65536).filter(x=>(x&0x46fe)===0x0298);
  const P=tables.filter(member), frequencies=range(4).map(p=>tables.filter(x=>pair(x)===p).length);
  assert(tables.length===64&&P.length===4&&P.every(x=>[0,3].includes(pair(x)))&&frequencies.every(n=>n===16),"source root");
  const funcs=range(256).map(i=>[i>>4,i&15]);
  const cells=[[0,0],[0,3],[1,0],[1,3]];
  const bit=(f,j,p)=>(f[j]>>p)&1;
  const sig=f=>cells.map(([j,p])=>bit(f,j,p));
  const states=range(81).map(n=>range(4).map(k=>Math.floor(n/3**k)%3-1));
  const totals=range(3).map(d=>({d,checked:0,certified:0,oldCertificateUnsafe:0,fullJointCertified:0,fullJointOldUnsafe:0}));
  const byQuery=range(4).map(m=>({channels:pop(m),mask:m,checks:0,certified:[0,0,0]}));
  for(const s of states){
    const candidates=funcs.map(f=>({f,changed:s.reduce((n,v,k)=>n+Number(v!==-1&&v!==sig(f)[k]),0)}));
    for(let m=0;m<4;m++){
      const js=range(2).filter(j=>m&(1<<j));
      for(let rv=0;rv<2**js.length;rv++){
        const rs=js.map((_,k)=>(rv>>k)&1);
        const mismatch=[0,1].map(i=>js.reduce((n,j,k)=>n+Number(s[2*j+i]!==-1&&s[2*j+i]!==rs[k]),0));
        const stable=Math.min(...mismatch)>0;
        const fullJoint=s.every(v=>v!==-1)&&m===3;
        byQuery[m].checks++;
        for(let d=0;d<=2;d++){
          let feasibleEqual=false,feasibleUnequal=false;
          for(const {f,changed} of candidates){
            if(changed>d)continue;
            for(let p=0;p<4;p++)if(js.every((j,k)=>bit(f,j,p)===rs[k])){
              if(p===0||p===3)feasibleEqual=true;else feasibleUnequal=true;
            }
          }
          assert(feasibleUnequal,"unequal feasibility");
          const exact=!feasibleEqual,formula=Math.min(...mismatch)>d;
          assert(exact===formula,"mismatch formula");
          const t=totals[d];t.checked++;t.certified+=Number(exact);t.oldCertificateUnsafe+=Number(stable&&!exact);
          t.fullJointCertified+=Number(fullJoint&&exact);t.fullJointOldUnsafe+=Number(fullJoint&&stable&&!exact);
          byQuery[m].certified[d]+=Number(exact);
        }
      }
    }
  }
  let coverageChecks=0,privateChecks=0;
  for(let s=0;s<16;s++){
    for(let subset=0;subset<16;subset++){
      let all=true;
      for(let change=1;change<16;change++){
        const b=s^change,observed=(s&subset)!==(b&subset);
        assert(observed===Boolean(subset&change),"coverage");
        all=all&&observed;coverageChecks++;
      }
      assert(all===(subset===15),"uniform separation");
    }
    for(let k=0;k<4;k++){
      const b=s^(1<<k);
      assert((s&~(1<<k))===(b&~(1<<k))&&s!==b,"private");
      privateChecks++;
    }
  }
  // A=x, B=y; drift swaps 00 and 01, affecting only one known equal cell.
  const stable=[12,10], drift=[12,9];
  const joint=(f,p)=>2*bit(f,0,p)+bit(f,1,p);
  const law=f=>range(4).map(r=>range(4).filter(p=>joint(f,p)===r).length);
  const stableLaw=law(stable),driftLaw=law(drift);
  const swap=[1,0,2,3];
  assert(range(4).every(p=>joint(drift,p)===joint(stable,swap[p])),"swap");
  assert(stableLaw.every((n,i)=>n===driftLaw[i]&&n===1),"law");
  assert(sig(stable).filter((v,k)=>v!==sig(drift)[k]).length===1,"one equal-cell drift");
  assert(joint(stable,1)===joint(drift,0),"old certificate false under drift");
  return {source:{tables:tables.length,P:P.map(x=>x.toString(16)),pairFrequencies:frequencies},totals,byQuery,coverageChecks,privateChecks,swap:{stable,drift,stableSignature:sig(stable),driftSignature:sig(drift),stableLaw,driftLaw,exactTV:0,stableInput:1,driftInput:0,commonReport:joint(drift,0)}};
}
console.log(JSON.stringify(run(),null,2));

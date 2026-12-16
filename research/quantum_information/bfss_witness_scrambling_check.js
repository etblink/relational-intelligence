"use strict";
function run(){
 const A=(...terms)=>{const m=new Map();for(const [k,r,i] of terms){let [x,y]=m.get(k)||[0,0];m.set(k,[x+r,y+i])}return new Map([...m].filter(([k,[r,i]])=>r||i))};
 const add=(...xs)=>A(...xs.flatMap(x=>[...x].map(([k,[r,i]])=>[k,r,i])));
 const scale=(x,a,b=0)=>A(...[...x].map(([k,[r,i]])=>[k,a*r-b*i,b*r+a*i]));
 const sign=(u,v)=>{let n=0;for(let j=0;j<9;j++)if(u&(1<<j))for(let k=0;k<j;k++)if(v&(1<<k))n++;return n%2?-1:1};
 const mul=(u,v)=>A(...[...u].flatMap(([k,[r,i]])=>[...v].map(([l,[s,t]])=>{let z=sign(k,l);return [k^l,z*(r*s-i*t),z*(r*t+i*s)]})));
 const mon=k=>A([k,1,0]), I=mon(0), pop=k=>k.toString(2).replaceAll("0","").length;
 const adj=x=>A(...[...x].map(([k,[r,i]])=>{let n=pop(k),s=n*(n-1)/2%2?-1:1;return [k,s*r,-s*i]}));
 const eq=(x,y)=>add(x,scale(y,-1)).size===0;
 const tr=x=>x.get(0)||[0,0];
 const ass=(p,m)=>{if(!p)throw Error(m)};
 const H=[0,1,2].map(j=>A([(1<<j)|(1<<(j+3)),0,1]));
 const J=[0,1,2].map(j=>A([(1<<j)|(1<<(j+6)),0,1]));
 const a=add(...H),x=add(...J),q=H.reduce(mul,I),y=scale(mul(q,x),0,1);
 const l=add(I,scale(q,0,1)),r=adj(l);
 ass(eq(scale(q,6),add(mul(mul(a,a),a),scale(a,-7))),"Q polynomial");
 ass(eq(mul(q,q),I)&&eq(adj(q),q),"Q involution");
 ass(eq(mul(q,x),scale(mul(x,q),-1)),"anticommute");
 ass(eq(adj(y),y)&&[...y.keys()].every(k=>pop(k)===6),"grade six");
 ass(eq(mul(l,r),scale(I,2)),"unitarity");
 ass(eq(mul(mul(l,x),r),scale(y,2))&&eq(mul(mul(r,y),l),scale(x,2)),"forward/inverse");
 ass(eq(mul(y,y),mul(x,x)),"squares");
 ass(tr(mul(x,x))[0]===3&&tr(mul(y,y))[0]===3,"trace square");
 let grade=Array.from({length:10},(_,k)=>({grade:k,checks:0,beforeNonzero:0,afterNonzero:0}));
 for(let k=0;k<512;k++){let g=grade[pop(k)];g.checks++;if(tr(mul(x,mon(k))).some(Boolean))g.beforeNonzero++;if(tr(mul(y,mon(k))).some(Boolean))g.afterNonzero++}
 ass(grade.slice(0,6).every(g=>g.afterNonzero===0)&&grade[6].afterNonzero===3,"blindness");
 let signs=[];for(let j=0;j<8;j++){let s=[0,1,2].map(k=>j&(1<<k)?1:-1);let p=I;for(let k=0;k<3;k++)p=mul(p,add(I,scale(J[k],s[k])));ass(tr(p)[0]===1,"joint projection trace times eight");signs.push(s.reduce((a,b)=>a+b,0))}
 ass(signs.reduce((a,b)=>a+Math.abs(b),0)===12,"trace distance");
 return {selectedLabels:9,embeddedLabels:48,identities:8,monomialChecks:512,grade,originalTerms:[...x],transformedTerms:[...y],normalizedTraceSquare:3,expectationGapBefore:2,expectationGapAfter:2,traceDistance:"1/2",jointSpectrum:signs};
}
console.log(JSON.stringify(run(),null,2));

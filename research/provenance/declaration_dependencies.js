function discover(files) {
  // Narrow lexical source intake, not Lean elaboration.
  function strip(s){
    let depth=0,out="";
    for(let i=0;i<s.length;i++){
      if(s.slice(i,i+2)==="/-"){depth++;out+="  ";i++;continue}
      if(depth&&s.slice(i,i+2)==="-/"){depth--;out+="  ";i++;continue}
      if(depth){out+=s[i]==="\n"?"\n":" ";continue}
      if(s.slice(i,i+2)==="--"){while(i<s.length&&s[i]!=="\n"){out+=" ";i++}if(i<s.length)out+="\n";continue}
      out+=s[i];
    }
    if(depth)throw Error("unclosed comment");
    return out;
  }
  function parse(s){
    const lines=strip(s).split("\n"),blocks=[];
    let active=null;
    for(let i=0;i<lines.length;i++){
      const line=lines[i],m=line.match(/^(def|abbrev|theorem)\s+([A-Za-z_][A-Za-z_0-9]*)\b/);
      if(m){active={kind:m[1],name:m[2],line:i+1,body:line.slice(m[0].length)+"\n"};blocks.push(active)}
      else if(/^#|^end\b/.test(line))active=null;
      else if(active)active.body+=line+"\n";
    }
    return {imports:lines.filter(x=>/^import /.test(x)),blocks};
  }
  const snapshots=files.map(r=>{
    const p=parse(r.primary),c=parse(r.consumer),all=p.blocks.concat(c.blocks),names=new Set(all.map(b=>b.name));
    const edges=Object.fromEntries(all.map(b=>[b.name,[...new Set((b.body.match(/[A-Za-z_][A-Za-z_0-9]*/g)||[]).filter(n=>names.has(n)&&n!==b.name))].sort()]));
    const closure={};
    for(const n of names){const visited=new Set();function visit(x){for(const y of edges[x])if(!visited.has(y)){visited.add(y);visit(y)}}visit(n);closure[n]=[...visited].sort()}
    return {revision:r.revision,primary:p,consumer:c,edges,closure};
  });
  const expected={Determines:[],determines_iff_ker:["Determines"],factorization_iff:[],defect_iff:["Determines","determines_iff_ker"],Complete:[],certificate_fiber:["Complete"],expansion_iff:["Complete","certificate_fiber"],withdrawal_iff:["Complete","certificate_fiber"],expansion_old_defect:[],withdrawal_old_defect:[],withdrawal_rank_loss:["Complete"],joint_withdrawal_control:["Determines"],Coeff:[],Old:[],expansion_consumer:["Coeff","Old","expansion_iff"],withdrawal_consumer:["Coeff","Old","withdrawal_iff"]};
  let checks=0;
  for(const r of snapshots){
    if(Object.keys(r.edges).length!==Object.keys(expected).length)throw Error("declaration count");
    for(const [name,v] of Object.entries(expected)){
      if(JSON.stringify(r.edges[name])!==JSON.stringify(v.slice().sort()))throw Error("edge discrepancy: "+name+" "+JSON.stringify(r.edges[name]));
      checks++;
    }
  }
  const changes=snapshots.slice(1).map((b,i)=>{
    const a=snapshots[i],old=Object.fromEntries(a.primary.blocks.map(x=>[x.name,x.body.trim()]));
    return {from:a.revision,to:b.revision,changed:b.primary.blocks.filter(x=>old[x.name]!==x.body.trim()).map(x=>x.name),imports_equal:JSON.stringify(a.primary.imports)===JSON.stringify(b.primary.imports)};
  });
  const r=snapshots.at(-1);
  const primaryRoots=new Set(r.primary.blocks.filter(b=>b.kind==="theorem").map(b=>b.name));
  return {checks,local_declarations:Object.keys(r.edges).length,direct_edges:Object.values(r.edges).reduce((s,x)=>s+x.length,0),edges:r.edges,closure:r.closure,lines:Object.fromEntries(r.primary.blocks.concat(r.consumer.blocks).map(x=>[x.name,x.line])),changes,consumer_theorem_direct:r.consumer.blocks.filter(b=>b.kind==="theorem").map(b=>[b.name,r.edges[b.name].filter(x=>primaryRoots.has(x))]),consumer_theorem_transitive:r.consumer.blocks.filter(b=>b.kind==="theorem").map(b=>[b.name,r.closure[b.name].filter(x=>primaryRoots.has(x))])};
}
const fs = require("node:fs");
const input = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
console.log(JSON.stringify(discover(input), null, 2));

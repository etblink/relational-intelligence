function retrieve(data){
 const words=s=>new Set(s.toLowerCase().match(/[a-z][a-z0-9_]{2,}/g)||[]);
 const jacc=(a,b)=>{let x=words(a),y=words(b);return [...x].filter(t=>y.has(t)).length/Math.max(1,new Set([...x,...y]).size)};
 const tags=s=>{s=s.toLowerCase();const t=[];if(/timeout|heartbeat/.test(s))t.push("timeout");if(/unused.*(simp|sum_apply)|simp.*unused/.test(s))t.push("unused-argument");if(/unnecessaryseqfocus|unnecessarysimpa|linter|warning[s]? as error/.test(s))t.push("strict-lint");if(/propositional negation|boolean negation|!decide|bool_not_eq/.test(s))t.push("boolean-elaboration");if(/unsolved goal|unsolved function/.test(s))t.push("unsolved");if(/rewrite .*match/.test(s))t.push("rewrite");if(/runner shutdown|exit code 143/.test(s))t.push("infrastructure");return t};
 return data.targets.map(t=>{
 const candidates=t.eligible.map(id=>data.donors.find(d=>d.id===id));
 const ts=tags(t.diagnostic);
 const rank=(score)=>candidates.map((d,i)=>({id:d.id,i,score:score(d)})).sort((a,b)=>b.score-a.score||b.i-a.i);
 const lexical=rank(d=>jacc(t.diagnostic,d.diagnostic));const typed=rank(d=>tags(d.diagnostic).filter(x=>ts.includes(x)).length);
 return {id:t.id,tags:ts,eligible:t.eligible,recency:candidates.at(-1)?.id??null,lexical:lexical[0]?.score>0?lexical[0].id:null,typed:typed[0]?.score>0?typed[0].id:null,lexical_scores:lexical,typed_scores:typed,typed_unmatched:ts.filter(x=>!typed[0]||!tags(data.donors.find(d=>d.id===typed[0].id).diagnostic).includes(x))};
 });
}
const fs=require("node:fs");
console.log(JSON.stringify(retrieve(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));

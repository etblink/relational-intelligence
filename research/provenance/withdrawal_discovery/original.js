// Expose only the full evaluator and separate input/output ordering, from a pinned local source.
const fs = require('node:fs');
const original = fs.readFileSync('../selective_revalidation.js','utf8');
const marker = '  const baseline=full(initial)';
if (original.split(marker).length !== 2) throw Error('unexpected fixture');
const prefix = original.slice(0,original.indexOf(marker));
const source = prefix + '  return {inputs, names: rules.map(r=>r[0]), full};\n}';
const {inputs,names,full} = Function(source+'\nreturn study();')();
const rows = Array.from({length:2**inputs.length},(_,x)=>{
  const s = full(Object.fromEntries(inputs.map((k,i)=>[k,!!(x & (1<<i))])));
  return names.map(k=>s[k]);
});
console.log(JSON.stringify({inputs,names,rows}));

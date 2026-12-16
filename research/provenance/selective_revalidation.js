function study(){
  const inputs=["receipt","audit","source","consumer","lean02","calibration","uniform","seed","omission"];
  const rules=[
    ["A",["receipt"],s=>s.receipt],
    ["B",["receipt","audit"],s=>s.receipt||s.audit],
    ["C",["receipt","source"],s=>s.receipt&&s.source],
    ["D",["receipt","consumer"],s=>s.receipt&&s.consumer],
    ["E",["C","D"],s=>s.C&&s.D],
    ["F",["lean02"],s=>s.lean02],
    ["G",["calibration","uniform"],s=>s.calibration&&s.uniform],
    ["H",["G","C"],s=>s.G&&s.C],
    ["I",["receipt","seed","omission"],s=>s.receipt&&s.seed&&s.omission]
  ];
  // Source-derived, prespecified challenge overlays; expected non-certified positive predicates.
  const scenarios=[
    ["no_change",[],""],
    ["historical_R1_consumer_difference",["consumer"],"DE"],
    ["hypothetical_source_difference",["source"],"CEH"],
    ["hypothetical_index_repair",["omission"],"I"],
    ["receipt_unavailable",["receipt"],"ACDEHI"],
    ["audit_unavailable",["audit"],""],
    ["both_failure_history_routes_unavailable",["receipt","audit"],"ABCDEHI"],
    ["unrelated_RI_LEAN_02_receipt_unavailable",["lean02"],"F"],
    ["calibration_record_unavailable",["calibration"],"GH"],
    ["uniform_model_premise_not_admitted",["uniform"],"GH"],
    ["seed_unavailable",["seed"],"I"],
    ["source_and_consumer_differ",["source","consumer"],"CDEH"]
  ];
  const fail=(x)=>{if(!x)throw Error("verification failure")};
  const initial=Object.fromEntries(inputs.map(k=>[k,true]));
  const full=(v)=>{let s={...v};for(const [k,_,f] of rules)s[k]=!!f(s);return s};
  const baseline=full(initial),cache={...baseline};let prev={...initial};
  const stale=Object.fromEntries(rules.map(([k])=>[k,baseline[k]]));
  const totals={events:0,claim_checks:0,full_evaluations:0,selective_evaluations:0,stale_unsupported_positive:0,stale_false_negative:0,selective_mismatches:0,unchanged_claims:0,changed_claims:0};
  const rows=[];
  for(const [id,off,expected] of scenarios){
    for(const restore of [false,true]){
      const now={...initial};if(!restore)for(const k of off)now[k]=false;
      const changed=new Set(inputs.filter(k=>prev[k]!==now[k]));Object.assign(cache,now);
      let evaluations=0;let before={...cache};
      for(const [k,deps,f] of rules)if(deps.some(d=>changed.has(d))){
        const next=!!f(cache);evaluations++;
        if(next!==cache[k])changed.add(k);cache[k]=next;
      }
      const reference=full(now);
      const missing=rules.map(([k])=>k).filter(k=>!reference[k]).join("");
      fail(missing===(restore?"":expected));
      let nchanged=0,staleWrong=0;
      for(const [k] of rules){
        fail(cache[k]===reference[k]);nchanged+=before[k]!==reference[k]?1:0;
        if(stale[k]&&!reference[k]){totals.stale_unsupported_positive++;staleWrong++;}
        if(!stale[k]&&reference[k])totals.stale_false_negative++;
      }
      totals.events++;totals.claim_checks+=rules.length;totals.full_evaluations+=rules.length;totals.selective_evaluations+=evaluations;
      totals.changed_claims+=nchanged;totals.unchanged_claims+=rules.length-nchanged;
      rows.push({event:id+(restore?":restore":""),not_certified:missing,full:rules.length,selective:evaluations,changed:nchanged,stale_unsupported:staleWrong});
      prev=now;
    }
  }
  return {claims:rules.length,scenarios:scenarios.length,initial_setup_evaluations:rules.length,totals,rows};
}
console.log(JSON.stringify(study(), null, 2));

# Balanced adaptation control
2026-12-21. Follow-up to RI_DRP_SELECTIVE_ADAPTATION_20261221.md. Equal diagnostic cost 5/block, switching cost 12 only on actual change, negligible threshold check for both immediate and two-block policies. Same delayed oracle and synthetic costs; no actual diagnostic implementation. Executed JS:
```js
const seqs={shift:[...Array(10).fill(8),...Array(10).fill(0),...Array(10).fill(8),...Array(10).fill(0)],alternating:Array.from({length:40},(_,i)=>i%2?0:8),stable:Array(40).fill(8)};
function run(seq,threshold){let mode=true,streak=0,total=0,changes=0;for(const k of seq){total+=(mode?30+(10-k)*20:200)+5;const desired=30+(10-k)*20<200;streak=desired!==mode?streak+1:0;if(streak>=threshold){mode=desired;streak=0;total+=12;changes++}}return {total,changes}}
return Object.fromEntries(Object.entries(seqs).map(([name,s])=>[name,{rigid:run(s,Infinity),immediate:run(s,1),selective:run(s,2)}]));
```
Results:
```json
{
  "shift": {
    "rigid": {
      "total": 6200,
      "changes": 0
    },
    "immediate": {
      "total": 5826,
      "changes": 3
    },
    "selective": {
      "total": 6016,
      "changes": 3
    }
  },
  "alternating": {
    "rigid": {
      "total": 6200,
      "changes": 0
    },
    "immediate": {
      "total": 9138,
      "changes": 39
    },
    "selective": {
      "total": 6200,
      "changes": 0
    }
  },
  "stable": {
    "rigid": {
      "total": 3000,
      "changes": 0
    },
    "immediate": {
      "total": 3000,
      "changes": 0
    },
    "selective": {
      "total": 3000,
      "changes": 0
    }
  }
}
```
Immediate switching beats selective on slow shifts; selective ties rigid on alternation and stable environments. Prior advantage over continual reoptimization does not establish advantage over cheap immediate switching. No universal superiority. Resource-constrained case study: user reports Instant-only reasoning availability. Treat as reported constraint, not measured model capability. Record retrieval absence separately from retrieval failure, recognition, reasoning, resource and verification failures. No controlled model comparison; do not infer subjective motivation from goal-directed behavior. Next investigate diagnostic acquisition without counterfactual oracle, then consolidate pinned research checkpoints. No Lean or model benchmark.
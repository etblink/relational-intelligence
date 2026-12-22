# Routing cost pilot
2026-12-21. Synthetic exact-ID lookup only; not an ICM or Aster evaluation. Two GitHub searches for Aster returned no matches, so existing fixture reuse was not established. All methods share exact-ID target and decoder. Folder charges full topic index and loads all topic records; indexed baseline uses same index to load exact record; certificate method charges full certificate index and loads exact record. Flat scans all records. No actual network, model, or Lean run. Bytes are ASCII JSON transfer sizes, not tokens, storage, latency or computation. Null denotes abstention on missing ID, not proof of global absence. Certificates add no value for this task. Next: locate pinned existing Aster fixture, include ambiguous semantic queries and invalid certificates; charge certificate generation and verification separately.

Executed JS (function body):
```js
const size=x=>JSON.stringify(x).length; // all fixture strings ASCII
const docs=Array.from({length:16},(_,i)=>({id:i,topic:Math.floor(i/4),value:i%2,pad:"x".repeat(128)}));
const index=docs.map(({id,topic})=>({id,topic}));
const cert=docs.map(({id,topic})=>({id,topic,scope:"exact-id",decoder:"value"}));
const results={flat:[],folder:[],indexed:[],certified:[]};
for(const id of [0,5,10,15,16]){
 for(const [name,meta,payload] of [["flat",null,docs],["folder",index,docs.filter(x=>x.topic===Math.floor(id/4))],["indexed",index,docs.filter(x=>x.id===id)],["certified",cert,docs.filter(x=>x.id===id)]]){
 const hit=payload.find(x=>x.id===id);
 results[name].push({id,bytes:(meta===null?0:size(meta))+size(payload),answer:hit?.value??null});
 }
}
return results;
```
Results:
```json
{
  "flat": [
    {
      "id": 0,
      "bytes": 2663,
      "answer": 0
    },
    {
      "id": 5,
      "bytes": 2663,
      "answer": 1
    },
    {
      "id": 10,
      "bytes": 2663,
      "answer": 0
    },
    {
      "id": 15,
      "bytes": 2663,
      "answer": 1
    },
    {
      "id": 16,
      "bytes": 2663,
      "answer": null
    }
  ],
  "folder": [
    {
      "id": 0,
      "bytes": 976,
      "answer": 0
    },
    {
      "id": 5,
      "bytes": 976,
      "answer": 1
    },
    {
      "id": 10,
      "bytes": 978,
      "answer": 0
    },
    {
      "id": 15,
      "bytes": 980,
      "answer": 1
    },
    {
      "id": 16,
      "bytes": 313,
      "answer": null
    }
  ],
  "indexed": [
    {
      "id": 0,
      "bytes": 478,
      "answer": 0
    },
    {
      "id": 5,
      "bytes": 478,
      "answer": 1
    },
    {
      "id": 10,
      "bytes": 479,
      "answer": 0
    },
    {
      "id": 15,
      "bytes": 479,
      "answer": 1
    },
    {
      "id": 16,
      "bytes": 313,
      "answer": null
    }
  ],
  "certified": [
    {
      "id": 0,
      "bytes": 1070,
      "answer": 0
    },
    {
      "id": 5,
      "bytes": 1070,
      "answer": 1
    },
    {
      "id": 10,
      "bytes": 1071,
      "answer": 0
    },
    {
      "id": 15,
      "bytes": 1071,
      "answer": 1
    },
    {
      "id": 16,
      "bytes": 905,
      "answer": null
    }
  ]
}
```
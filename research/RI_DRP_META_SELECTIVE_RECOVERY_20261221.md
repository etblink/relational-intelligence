# Selective recovery under reversible spreading
2026-12-21. Classical F2^4 unrestricted states. Rows [3,6,12,8] encode y=(a+b,b+c,c+d,d); invertible triangular map. Target q=a+c (mask 5). Optional direct probe row 5. Synthetic additive costs [1,1,1,1,3]. Enumerate all 32 subsets; row span via iterative XOR closure; target sufficient iff 5 in span; full sufficient iff span size 16. Results:
{
  "subsets": 32,
  "targetSufficient": 20,
  "fullSufficient": 4,
  "minTarget": [
    {
      "ids": [
        0,
        1
      ],
      "cost": 2,
      "target": true,
      "full": false
    }
  ],
  "minFull": [
    {
      "ids": [
        0,
        1,
        2,
        3
      ],
      "cost": 4,
      "target": true,
      "full": true
    }
  ]
}
Reproduction: for each mask 0..31 select rows, start span={0}, for each selected row r replace span by union(span,{v XOR r:v in span}); sum costs. Target recovered via y1 XOR y2. No empirical cost or quantum claim. Static nondisturbing acquisition assumed; not yet a solution to state-changing scheduling. Next: allow known reversible probe transitions, transport each observation row to initial coordinates, compare schedules and costs. BFSS qualified dependency audit and verbatim original META archival still outstanding. M.10 open.
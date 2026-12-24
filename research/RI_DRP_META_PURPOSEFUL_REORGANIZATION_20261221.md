# Purposeful reorganization of accessibility
2026-12-21. Classical unrestricted F2² state (a,b), only a directly readable, target a XOR b. T(a,b)=(a XOR b,b), involution. Exhaustive four-state results:
[
  {
    "initial": [
      0,
      0
    ],
    "target": 0,
    "before": 0,
    "after": 0,
    "restored": [
      0,
      0
    ]
  },
  {
    "initial": [
      0,
      1
    ],
    "target": 1,
    "before": 0,
    "after": 1,
    "restored": [
      0,
      1
    ]
  },
  {
    "initial": [
      1,
      0
    ],
    "target": 1,
    "before": 1,
    "after": 1,
    "restored": [
      1,
      0
    ]
  },
  {
    "initial": [
      1,
      1
    ],
    "target": 0,
    "before": 1,
    "after": 0,
    "restored": [
      1,
      1
    ]
  }
]
Synthetic costs: read a=1, read b through optional expensive access=4, T=2 each. Read only insufficient; T then read costs 3; T/read/T restores initial state costs 5; read both costs 5. Reading is nondisturbing and receipt retained outside transformed registers, costs additive, T available despite restricted read access. These are candidate policy comparisons, not universal optimum under unspecified operations. If T unavailable or expensive, advantage disappears. T requires control access to hidden b; distinguish observation access from transformation access. No quantum simulation, BFSS theorem transfer, or M.10 discharge. Next investigate operation availability and target-directed schedule search with restoration constraint. Original June packet verbatim archive and BFSS dependency audit outstanding.
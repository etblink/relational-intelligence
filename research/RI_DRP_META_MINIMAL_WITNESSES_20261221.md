# M.10 finite witness study
2026-12-21. New work, not original June packet. Four unrestricted states (K,C) in {0,1}², K accessible required information, C correct processing given supplied information, Y=KC. Deterministic, exact, independent coordinates assumed. Probe library Y,K,C. K is ideal access audit, C ideal controlled supplied-information test; neither assumed available for real models. Exhaustive JS results:
```json
[
  {
    "names": [],
    "fibers": {
      "": [
        "00",
        "01",
        "10",
        "11"
      ]
    },
    "identifiesBoth": false
  },
  {
    "names": [
      "Y"
    ],
    "fibers": {
      "0": [
        "00",
        "01",
        "10"
      ],
      "1": [
        "11"
      ]
    },
    "identifiesBoth": false
  },
  {
    "names": [
      "K"
    ],
    "fibers": {
      "0": [
        "00",
        "01"
      ],
      "1": [
        "10",
        "11"
      ]
    },
    "identifiesBoth": false
  },
  {
    "names": [
      "Y",
      "K"
    ],
    "fibers": {
      "11": [
        "11"
      ],
      "00": [
        "00",
        "01"
      ],
      "01": [
        "10"
      ]
    },
    "identifiesBoth": false
  },
  {
    "names": [
      "C"
    ],
    "fibers": {
      "0": [
        "00",
        "10"
      ],
      "1": [
        "01",
        "11"
      ]
    },
    "identifiesBoth": false
  },
  {
    "names": [
      "Y",
      "C"
    ],
    "fibers": {
      "11": [
        "11"
      ],
      "00": [
        "00",
        "10"
      ],
      "01": [
        "01"
      ]
    },
    "identifiesBoth": false
  },
  {
    "names": [
      "K",
      "C"
    ],
    "fibers": {
      "10": [
        "10"
      ],
      "11": [
        "11"
      ],
      "00": [
        "00"
      ],
      "01": [
        "01"
      ]
    },
    "identifiesBoth": true
  },
  {
    "names": [
      "Y",
      "K",
      "C"
    ],
    "fibers": {
      "111": [
        "11"
      ],
      "000": [
        "00"
      ],
      "001": [
        "01"
      ],
      "010": [
        "10"
      ]
    },
    "identifiesBoth": true
  }
]
```
Only {K,C} and {Y,K,C} identify both coordinates. Thus unique inclusion-minimal subset of this library is {K,C}; two binary outputs also necessary by counting for four states. Y alone has failure fiber {00,01,10}. Y,C cannot distinguish 00 from 10; Y,K cannot distinguish 00 from 01. Executable reconstruction: enumerate masks 0..7 over [Y,K,C], group four states by selected outputs, test singleton fibers. Conditional theorem only; no universal minimality across arbitrary probes, no empirical capability claim. Controlled supply must preserve task and relevant bearer state; access audit must not require the very processing capacity being tested. K is access not philosophical knowledge. M.10 remains open: source descent, mode separation, semantic attribution and admissibility not discharged. Next test imperfect probes and intervention side effects. Full historical packet still needs verbatim archival copy; prior synopsis 6c017aafb072c3772962cc11d89362e994a1f302.
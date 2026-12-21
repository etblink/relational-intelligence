"""Rebuild the two self-contained FIXED52 proof excerpts from pinned files."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

BASE = "https://raw.githubusercontent.com/etblink/math/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/local-exact/"


def source(name, digest):
    with urlopen(BASE + name, timeout=45) as response:
        data = response.read()
    if sha256(data).hexdigest() != digest:
        raise ValueError("Unexpected source for " + name)
    return data.decode("utf-8")


weighted = source("BFSSFixed52WeightedMoments.lean", "207dfb09b3e1c412f1557180df3021d9ce2e370e2002dc5a2631a0802a89af7c")
stein = source("BFSSFixed52Stein.lean", "5899ebe5c7f0c9effba4721f877abfd191fcabad16ff027d107591b013b1c58f")
header = """import Mathlib.Tactic
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.MeasureTheory.Integral.Pi
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

set_option autoImplicit false
noncomputable section
namespace FCP.BFSSFixed52GaussianVolume
abbrev Color := Fin 3
abbrev Index := Fin 9 × Color
end FCP.BFSSFixed52GaussianVolume
namespace FCP.BFSSFixed52WeightedMoments
open MeasureTheory Real MvPolynomial
open scoped Matrix
open FCP.BFSSFixed52GaussianVolume
"""
body = weighted[weighted.index("def moment :"):weighted.index("def pull ")]
tail = stein[stein.index("namespace FCP.BFSSFixed52Stein"):stein.index("#print axioms")]
Path("RI_LEAN_07_Donor.lean").write_text(
    header + body + "end FCP.BFSSFixed52WeightedMoments\n" + tail +
    "end FCP.BFSSFixed52Stein\nend\n"
    "#print axioms FCP.BFSSFixed52WeightedMoments.polynomial_moment\n"
    "#print axioms FCP.BFSSFixed52Stein.stein\n", encoding="utf-8")

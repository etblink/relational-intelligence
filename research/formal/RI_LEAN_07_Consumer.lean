import RI_LEAN_07_Gram

set_option autoImplicit false
namespace RIGramConsumer

theorem triangle {J : RIGram.Table} (h : RIGram.Pivots J) :
    J 0 0 1 1 1 1 = J 0 0 0 0 2 2 :=
  RIGram.forward h 0 0 0 1 1

theorem weighted {J : RIGram.Table} (h : RIGram.Pivots J) :
    J 2 1 2 1 3 1 = J 2 1 1 0 4 2 :=
  RIGram.forward h 2 1 1 3 1

end RIGramConsumer

#print axioms RIGramConsumer.triangle
#print axioms RIGramConsumer.weighted

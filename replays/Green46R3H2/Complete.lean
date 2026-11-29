import LeafR1H1R1H1R1H1R1H1
import LeafR1H1R1H1R1H1R1H2R1H1R1H1R1H1
import LeafR1H1R1H1R1H1R1H2R1H1R1H1R1H2
import LeafR1H1R1H1R1H1R1H2R1H1R1H1R1H3
import LeafR1H1R1H1R1H1R1H2R1H1R1H2
import LeafR1H1R1H1R1H1R1H2R1H1R1H3
import LeafR1H1R1H1R1H1R1H2R1H1R1H4
import LeafR1H1R1H1R1H1R1H2R1H2
import LeafR1H1R1H1R1H2
import LeafR1H1R1H1R1H3
import LeafR1H1R1H2
import LeafR1H2

import OMAReductions.R_Green46_green_46_variants_lower_R3_H2_R1

/-! This replay combines the two previously certified Green 46 R1 sieve estimates with
the explicit interval constructed by the new R3.H2 reduction. The equalities check
that the two inputs are definitionally identical to the accepted R1 hypotheses. -/

example : OMA.R_Green46_green_46_variants_lower_R3_H2_R1.H1 =
    OMA.R_Green46_green_46_variants_lower_R1.H1 := rfl
example : OMA.R_Green46_green_46_variants_lower_R3_H2_R1.H2 =
    OMA.R_Green46_green_46_variants_lower_R1.H2 := rfl

theorem OMA.solution : OMA.R_Green46_green_46_variants_lower_R3.H2 := by
  have progressionEstimate :=
    OMA.R_Green46_green_46_variants_lower_R1_H1_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1.main
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H1R1H1R1H1
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H1R1H1R1H2
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H1R1H1R1H3
  have sieveWeights :=
    OMA.R_Green46_green_46_variants_lower_R1_H1_R1_H1_R1_H1_R1_H2_R1_H1_R1.main
      progressionEstimate
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H1R1H2
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H1R1H3
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H1R1H4
  have typicalAssignments :=
    OMA.R_Green46_green_46_variants_lower_R1_H1_R1_H1_R1_H1_R1_H2_R1.main
      sieveWeights
      GreenR1Result.LeafR1H1R1H1R1H1R1H2R1H2
  have shiftLaws :=
    OMA.R_Green46_green_46_variants_lower_R1_H1_R1_H1_R1_H1_R1.main
      GreenR1Result.LeafR1H1R1H1R1H1R1H1
      typicalAssignments
  have fractionalCover :=
    OMA.R_Green46_green_46_variants_lower_R1_H1_R1_H1_R1.main
      shiftLaws
      GreenR1Result.LeafR1H1R1H1R1H2
      GreenR1Result.LeafR1H1R1H1R1H3
  have sievedPrimes :=
    OMA.R_Green46_green_46_variants_lower_R1_H1_R1.main
      fractionalCover
      GreenR1Result.LeafR1H1R1H2
  exact
    OMA.R_Green46_green_46_variants_lower_R3_H2_R1.main
      sievedPrimes
      GreenR1Result.LeafR1H2
example : _root_.OMA.R_Green46_green_46_variants_lower_R3.H2 := _root_.OMA.solution

#print axioms OMA.solution

import Rubinstein.Lecture05.ConsumerProblem
import Rubinstein.Lecture05.DemandFunction
import Rubinstein.Lecture05.LawOfDemand
import Rubinstein.Lecture06.Technology
import Rubinstein.Lecture06.SupplyFunction
import Rubinstein.Lecture06.SupplyProperties
import Exams.MIT14121.MonopolyOutput
import Exams.MIT14121.IncreasingDifferences
import Exams.MIT14121.DemandElasticity

-- book/lean/Rubinstein/Lecture05/ConsumerProblem.lean
-- import direction Lecture 5 → Lecture 2 is one-way (CLAUDE.md §3.3)., import Rubinstein.Lecture02.Debreu, import Rubinstein.Lecture03.Choice, import Rubinstein.Lecture04.Continuity, import Rubinstein.Lecture04.Convexity, import Mathlib.Algebra.BigOperators.Group.Finset.Basic, import Mathlib.Analysis.Normed.Module.FiniteDimension, import Mathlib.Topology.MetricSpace.Bounded
-- L119
#check @Rubinstein.Lecture05.budgetSet
#print axioms Rubinstein.Lecture05.budgetSet
#print Rubinstein.Lecture05.budgetSet
-- L343
#check @Rubinstein.Lecture05.exists_isBestIn_budgetSet_of_isContinuous
#print axioms Rubinstein.Lecture05.exists_isBestIn_budgetSet_of_isContinuous
-- L580
#check @Rubinstein.Lecture05.eq_of_isBestIn_budgetSet_of_isStrictlyConvex
#print axioms Rubinstein.Lecture05.eq_of_isBestIn_budgetSet_of_isStrictlyConvex
-- book/lean/Rubinstein/Lecture05/DemandFunction.lean
-- import Rubinstein.Lecture04.Continuity, import Rubinstein.Lecture05.ConsumerProblem, import Mathlib.Analysis.Real.Sqrt, import Mathlib.Algebra.BigOperators.Group.Finset.Basic
-- L549
#check @Rubinstein.Lecture05.demandCorrespondence
#print axioms Rubinstein.Lecture05.demandCorrespondence
#print Rubinstein.Lecture05.demandCorrespondence
-- L580
#check @Rubinstein.Lecture05.demandCorrespondence_closedGraph_of_isContinuous
#print axioms Rubinstein.Lecture05.demandCorrespondence_closedGraph_of_isContinuous
-- book/lean/Rubinstein/Lecture05/LawOfDemand.lean
-- import Rubinstein.Lecture05.ConsumerProblem, import Mathlib.Algebra.BigOperators.Group.Finset.Basic
-- L170
#check @Rubinstein.Lecture05.compensated_law_of_demand
#print axioms Rubinstein.Lecture05.compensated_law_of_demand
-- book/lean/Rubinstein/Lecture06/Technology.lean
-- import Rubinstein.Lecture04.Monotonicity, import Mathlib.Analysis.Convex.Basic, import Mathlib.Data.Fin.Tuple.Basic, import Mathlib.Order.Bounds.Defs
-- L148
#check @Rubinstein.Lecture06.nonIncreasingReturnsToScale
#print axioms Rubinstein.Lecture06.nonIncreasingReturnsToScale
-- L277
#check @Rubinstein.Lecture06.productionFunction
#print axioms Rubinstein.Lecture06.productionFunction
#print Rubinstein.Lecture06.productionFunction
-- book/lean/Rubinstein/Lecture06/SupplyFunction.lean
-- import Rubinstein.Lecture04.Monotonicity, import Mathlib.Algebra.BigOperators.Group.Finset.Basic, import Mathlib.Data.Fintype.Fin, import Mathlib.Data.Fin.Tuple.Basic, import Mathlib.Data.Real.Basic, import Mathlib.Order.Bounds.Defs
-- L164
#check @Rubinstein.Lecture06.IsProducerSolution
#print axioms Rubinstein.Lecture06.IsProducerSolution
#print Rubinstein.Lecture06.IsProducerSolution
-- L180
#check @Rubinstein.Lecture06.profitFunction
#print axioms Rubinstein.Lecture06.profitFunction
#print Rubinstein.Lecture06.profitFunction
-- L217
#check @Rubinstein.Lecture06.supplyFunction
#print axioms Rubinstein.Lecture06.supplyFunction
#print Rubinstein.Lecture06.supplyFunction
-- L224
#check @Rubinstein.Lecture06.supplyFunction_isProducerSolution
#print axioms Rubinstein.Lecture06.supplyFunction_isProducerSolution
-- L351
#check @Rubinstein.Lecture06.costFunction
#print axioms Rubinstein.Lecture06.costFunction
#print Rubinstein.Lecture06.costFunction
-- book/lean/Rubinstein/Lecture06/SupplyProperties.lean
-- import Rubinstein.Lecture06.SupplyFunction, import Mathlib.Analysis.Real.Sqrt, import Mathlib.Analysis.Convex.Basic
-- L199
#check @Rubinstein.Lecture06.supplyFunction_scale_invariant
#print axioms Rubinstein.Lecture06.supplyFunction_scale_invariant
-- L494
#check @Rubinstein.Lecture06.supplyFunction_continuous
#print axioms Rubinstein.Lecture06.supplyFunction_continuous
-- L565
#check @Rubinstein.Lecture06.supplyFunction_law_of_supply
#print axioms Rubinstein.Lecture06.supplyFunction_law_of_supply
-- L622
#check @Rubinstein.Lecture06.supplyFunction_coord_lt_of_price_increase
#print axioms Rubinstein.Lecture06.supplyFunction_coord_lt_of_price_increase
-- exams/lean/Exams/MIT14121/MonopolyOutput.lean
-- import Mathlib.Order.Filter.Extr, import Mathlib.Data.Real.Basic
-- L34
#check @Exams.MIT14121.PS5.monopolyOutput_antitoneOn_unitCost
#print axioms Exams.MIT14121.PS5.monopolyOutput_antitoneOn_unitCost
-- exams/lean/Exams/MIT14121/IncreasingDifferences.lean
-- import Mathlib.Data.Real.Basic, import Mathlib.Order.Monotone.Defs, import Mathlib.Analysis.Convex.Deriv
-- L22
#check @Exams.MIT14121.PS6.increasingDifferences_comp_fst
#print axioms Exams.MIT14121.PS6.increasingDifferences_comp_fst
-- L103
#check @Exams.MIT14121.PS6.increasingDifferences_comp_sub_iff_concaveOn
#print axioms Exams.MIT14121.PS6.increasingDifferences_comp_sub_iff_concaveOn
-- exams/lean/Exams/MIT14121/DemandElasticity.lean
-- import Mathlib.Analysis.SpecialFunctions.Log.Deriv, import Mathlib.Analysis.Calculus.MeanValue, import Mathlib.Analysis.Convex.Mul
-- L104
#check @Exams.MIT14121.PS6.antitone_abs_elasticity_iff_increasingDifferences_log
#print axioms Exams.MIT14121.PS6.antitone_abs_elasticity_iff_increasingDifferences_log
-- L138
#check @Exams.MIT14121.PS6.HasIncreasingDifferencesLog
#print axioms Exams.MIT14121.PS6.HasIncreasingDifferencesLog
#print Exams.MIT14121.PS6.HasIncreasingDifferencesLog
-- L157
#check @Exams.MIT14121.PS6.aux_profit_singleCrossing
#print axioms Exams.MIT14121.PS6.aux_profit_singleCrossing
-- L178
#check @Exams.MIT14121.PS6.aux_le_of_isMaxOn_of_isGreatest_singleCrossing
#print axioms Exams.MIT14121.PS6.aux_le_of_isMaxOn_of_isGreatest_singleCrossing
-- L195
#check @Exams.MIT14121.PS6.greatest_maximizer_le_of_hasIncreasingDifferencesLog
#print axioms Exams.MIT14121.PS6.greatest_maximizer_le_of_hasIncreasingDifferencesLog
-- L217
#check @Exams.MIT14121.PS6.hasIncreasingDifferencesLog_iff_antitone_abs_elasticity
#print axioms Exams.MIT14121.PS6.hasIncreasingDifferencesLog_iff_antitone_abs_elasticity
-- L254
#check @Exams.MIT14121.PS6.concaveOn_profit_of_concaveOn_demand
#print axioms Exams.MIT14121.PS6.concaveOn_profit_of_concaveOn_demand
-- L280
#check @Exams.MIT14121.PS6.not_exists_hasIncreasingDifferencesLog_not_concaveOn_demand_not_greatest_maximizer_le
#print axioms Exams.MIT14121.PS6.not_exists_hasIncreasingDifferencesLog_not_concaveOn_demand_not_greatest_maximizer_le
-- L349
#check @Exams.MIT14121.PS6.not_forall_concaveOn_demand_of_greatest_maximizer_le
#print axioms Exams.MIT14121.PS6.not_forall_concaveOn_demand_of_greatest_maximizer_le

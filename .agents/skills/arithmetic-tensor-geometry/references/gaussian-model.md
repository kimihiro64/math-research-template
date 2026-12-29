# Gaussian-model source atlas and usable transfer checks

## Provenance and limits

The anonymous [constantterm/gln source tree](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451), reviewed at commit `9924a353b78b2920c20fdf585ae0e302d6206451`, develops a broad Gaussian-model approach to tensor systems, planar networks, arithmetic geometry and reciprocity. License: Apache-2.0. Toolchain at that revision: Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. This atlas is an independent paraphrase of selected source statements and deductions, **not** an imported library or a kernel/axiom audit. The source declarations and proof terms were inspected, not independently compiled. Recheck the exact declaration, dependencies, typeclass assumptions, statement equivalence and axiom boundary before using any of them as a proof input. A differing local Lean version needs a compatible port, not an assumed import.

In this repository `Challenge.lean` contains the comparator specification (including deliberate sorry placeholders); `comparator.json` points to `Results.All` as the solution. Headline declarations have proof bodies in `Results/Main.lean` and `Results/Definitions.lean`. Do not conclude that a target is proved from its presence in Challenge, or that a solution must be unfinished merely because the challenge has placeholders. Conversely, proof terms in source do not certify successful kernel replay or mathematical fidelity.

Use the following atlas to choose the *smallest* applicable source closure. All file paths are relative to the pinned upstream root. The abbreviation A below is `GaussianModel/AbcAndZeta/`. Pinned links are provided for the key branches.

## 1. Exact topology before pricing: planar patch division

Primary source: [ForMathlib/Combinatorics/SurfaceMap/Division.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/Combinatorics/SurfaceMap/Division.lean).

A useful, graph-independent constructive idea is **mass-priced cluster merging**, not geometric shape matching. Start with a finite combinatorial surface map, uniquely named vertices, maximum vertex degree four, paired internal darts without repetitions, genus at most gamma. For a cluster labeling a and positive integer G, let d(m,n) count oriented internal darts from cluster m to cluster n. Define
$$
M_m=4|a^{-1}(m)|+G\sum_{n\ne m}d(m,n).
$$
A neighboring cluster n is heavy for m if
$$
M_m<48Gd(m,n).
$$
The source chooses fixed receivers by traversing a finite total order in reverse priority order: a name stays if it has no already-settled later heavy fixed receiver; otherwise it joins the latest eligible fixed receiver. Alternate the order at successive rounds. This is a star merge, not an arbitrary simultaneous merger that could produce chains or double-charge edges. Recompute masses after every round; connectivity is preserved. The source uses noncomputable finite choices, but this particular finite-order rule has a direct deterministic executable implementation using adjacency counts.

Relevant declarations:

- `exists_forall_isNextName`, `IsNextName.unique`, `next_next_eq_and_isHeavy_next`: ordering gives unique routing to distinct fixed receivers.
- `sum_clusterMass`: count actual cluster sizes and outgoing darts jointly, before cancellation.
- `clusterMass_next_le`, `card_cut_next_le`: receiver mass grows by at most 49; disappearing darts pay for the incident moved mass.
- `isConnected_cluster`, `cluster_eq_of_le`: connected, nested cluster partitions.
- `GenusLE.mul_dartCount_le`, `card_cut_add_two_le`: a bounded-genus sparse quotient controls remaining light contacts. If B bounds all masses through round s+1, D_s counts oriented crossing darts, then
$$
96G D_{s+2}\le95G D_s+4|V|+\gamma B.
$$
- `clusterMass_le`, `card_cut_le`: for G = 2^g, after 192g rounds,
$$
B_g=4(G+1)49^{192g},\qquad
G D_{192g}\le8|V|+\gamma B_g,
$$
and each cluster mass is at most B_g. For a planar map gamma=0; each ordinary internal intercluster edge counts twice, so at most 4|V|/G such edges cross. In nonzero genus retain the genus term. External legs are not internal crossing darts.

These statements require the actual embedded surface map, not merely a drawing or an arbitrary constraint graph derived from a planar graph. Planarity need not survive a projection onto all pairwise reachability conflicts. Check the degree bound after gadgets, the uniqueness of names, dart orientation and connectedness after every contraction. On an explicit finite graph of size n and O(n) edges, one can compute the heavy-neighbor merges by scanning adjacency counts and sorted names in O(n log n) basic work per round (or O(n^2) with a simple dense table), including logarithmic-sized integer arithmetic for G polynomial in n. This is an independent algorithmic translation, not a complexity theorem asserted by the source.

**Scale audit.** B_g can be enormous. Polynomial B_g for g = O(log n) controls the number of vertices in a cluster, not the number of boundary assignments or internal states. A binary label on b independent boundary ports has 2^b assignments. A polynomial number of ports is not a polynomial-size explicit response table. To use this division as part of an exact polynomial procedure, either bound independent active ports logarithmically, construct a polynomial implicit representation closed under gluing, or give an exact alternative polynomial optimizer. A fixed g yields bounded cluster size independent of n but can leave linearly many seams. At G>8n the cut bound in genus zero permits no intercluster darts at all; on a connected graph this is one cluster, not a smaller optimization problem.

### Independent weighted extension of the cut decay

The raw vertex-count mass in the source can be replaced by any supplied
nonnegative additive vertex weights. This is an independent symbolic
deduction, not a named source theorem or a kernel-audited formalization.
Let W be their total, M(C) their sum on C plus G times the outgoing dart
count, and keep the same heavy rule and alternating fixed-receiver
ordering. Write D_s for crossing darts and I_s for crossing darts incident
to any moving cluster in round s. Every moved cluster's mass is paid by
48G times its joining edge count. Joining edges are distinct across movers,
and they cease to be crossing edges. Therefore
$$
48G D_{s+1}+G I_s\le48G D_s.
$$
The mass of a receiver grows by at most a factor of 49, using the same
payment and its outgoing dart count.

Let K_s count the darts between clusters staying fixed in both rounds.
Each ordered stationary pair (R,S) has one round where R precedes S.
Its absence of a heavy later fixed receiver forces
48G d_s(R,S)<=M_s(R)+M_{s+1}(R).
Contract the connected stationary clusters in the actual planar quotient
and suppress parallel edges. A simple planar graph has a degeneracy
ordering with out-degree at most five (by Euler's planar edge bound and
successive vertex deletion). Orient according to that ordering, charge
each parallel bundle to its tail, then double for darts. This gives
$$
48G K_s\le10\sum_R(M_s(R)+M_{s+1}(R))
\le20(W+G D_s).
$$
The crossing dart inventory is covered by the two moved inventories and
K_s. Twice the sum of the two paid merge inequalities, followed by this
cover and the light bound, gives
$$
96G D_{s+2}\le94G D_s+2G K_s\le95G D_s+W.
$$
Iterating with rho=95/96,
$$
G D_{2j}\le\rho^j G D_0+W(1-\rho^j).
$$
If W>0, choosing j>=96 ln(max(1,G D_0/W)) makes G D_{2j}<=2W.
If W=0, iteration eventually eliminates all intercluster darts. For
G=2^g and j=96g, the bound G D<=D_0+W holds. These constants use
oriented crossing darts (two per ordinary edge). The genus-zero assumption
is decisive at the planar-degeneracy step; no arbitrary nonplanar
constraint projection is covered.

This form lets an independently proved additive information ledger replace
raw vertex mass. It does not prove that a heavy merge preserves a nonlinear
optimization target, that all information is additive, or that a merged
patch has a polynomially enumerable exact response. Establish those
conditions separately before optimizing. In a bit-complexity argument
choose the scale from explicitly represented rational/integer charges, not
an uncomputable real or unknown optimal value.

## 2. Exact patch responses and shared gluing

Primary sources:
[VertexReduction/Patches.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/VertexReduction/Patches.lean),
[VertexModels/Gluing.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/VertexModels/Gluing.lean),
[VertexModels/Grouping.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/VertexModels/Grouping.lean).

- `exists_isDivision`: cluster labeling is canonical under the specified local coverage and merge rules. `contractsTo_orderedPorts` identifies the contracted patch perimeter; `isCombinatorialMap_orderedPorts` preserves its cyclic port order. `massBound` is the preceding B_g, not a bound on all patch configurations.
- `exists_partitionFunction_patchModel_eq`: for degree at most four in a disc model with e+1 exterior legs, assign each original compatible configuration K a cut count cut(K). The bound is
$$
G\,\mathrm{cut}(K)\le8|K|+G(e+1).
$$
Replacing each patch by its sum over compatible internal configurations, with weight multiplied by a variable to the number of ordered ports, gives exactly the original weighted sum with that cut marker. This applies even when the patch decomposition depends on the configuration; local labels enforce legal reconstruction. It is a partition-function identity over a commutative ring, not an assertion that the huge sum can be evaluated cheaply.
- `partitionFunction_glued`: the global partition function equals the sum over *shared* seam labelings of the product of regional partition functions. `FormsMaps.partitionFunction_sum`, `prod_sum_eq_sum_sections` and `FormsDiscs.partitionFunction_substitute` (A/NonTreeFunctional/VertexReduction/DegreeReduction.lean) give exact grouped and substituted configurations. In A/NonTreeFunctional/Uncrossing/PlanarTensorNetwork.lean, `IsPlanarContraction.step` attaches a local tensor with at most four combined old and new legs; `IsPlanarContraction.mono` only relaxes the allowed vertex count.

Transfer to support/optimization requires a **separate** semantics argument. With nonnegative integer weights, existence of a nonzero coefficient is equivalent to a nonempty witness fiber. With a signed or finite-field reading, nonzero coefficients certify existence but cancellation can conceal it. A tropical maximum version needs a proof that compatibilities and witnesses are preserved, not a substitution into the commutative-ring theorem. Work over the Boolean or max-plus semiring directly when appropriate (finite distributivity supplies basic gluing). Preserve each boundary response and compatible predecessor, not merely its scalar optimum.

Test a two-region interface: each has a best boundary bit locally, but their preferred bits disagree. The sum of local optima is an upper bound, not a feasible global optimum. A correct gluing either selects one common bit and pays the actual local losses or finds a joint change. Multiple interfaces must share the same label, including nonlocal repeated readers.

## 3. Non-tree functional and what the reduction proof does *not* give

Primary sources: [NonTreeFunctional/Tensor/Functional.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/Tensor/Functional.lean),
[NonTreeFunctional/Main.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/Main.lean).

A tensor functional is an additive-character-valued cost on tensor classes, with nonnegativity and the order/majorization law `Obeys`. Its GHZ rate is the logarithm of the value of a binary shared diagonal, divided by log 2; pairwise GHZ rates define distance. Tensor-class addition multiplies values. `HasNonTreeFunctional` asserts that on four labeled sites one such functional has
$$
d(0,2)+d(1,3)>
\max\{d(0,1)+d(2,3),d(0,3)+d(1,2)\}.
$$
This is a strict crossing excess over *both* noncrossing pairings; it is not the ordinary triangle inequality. A tree metric cannot have a unique largest of the three paired sums. The existence theorem and the subsequent normed-plane construction distinguish planar non-tree information from tree/cut information. They do not make a four-point detector an efficient evaluation oracle for arbitrary tensors.

The proof of `PlaneNet.hasNonTreeFunctional` proceeds by contradiction. It assumes the negation and uses `reducesVertices_of_not_hasNonTreeFunctional` to violate an independently established non-reducibility assertion. In particular **do not promote any of the following conditional results to a graph algorithm**:
- A/NonTreeFunctional/Uncrossing/ThinCycles.lean: `eventually_exists_thinCycles`, `eventually_hasThinApproximation`.
- A/NonTreeFunctional/Uncrossing/PatchLemma.lean: `eventually_isSumOfPlanarCounts`.
- A/NonTreeFunctional/VertexReduction/PatchReplacement.lean: `DiscModel.eventually_exists_rewrite`.
- A/NonTreeFunctional/VertexReduction/Main.lean: `eventually_reducesVertices_mul`.
- A/NonTreeFunctional/Main.lean: `reducesVertices_of_not_hasNonTreeFunctional`.

Inspect their surrounding variables as well as displayed theorem binders: the common hypothesis is no non-tree functional for the relevant normed domain, while the same development proves one exists. The counterfactual uniform shrinkage cannot be used affirmatively. In addition, the construction uses asymptotic quantifiers, potentially many summands, and modular/dyadic approximations; even an admissible existence proof would need effective construction and conservative bit-complexity estimates.

Unconditional reusable substeps include `IsNonCrossing.exists_ear` and `IsNonCrossing.isPlanarContraction_sum` in A/NonTreeFunctional/Uncrossing/Tree.lean; the latter needs a noncrossing pair-product network and an injection of the pair alphabet into the wire alphabet. `potential_cycle_add_le`, `exists_diagonals_or_isNonCrossing` in PatchLemma.lean organize crossing defects. Check their exact graph/alphabet conditions; a noncrossing drawing of two layers does not imply that all interactions among layers are noncrossing.

## 4. Tight-set dichotomy, minimal geometric observers, and spreading

Primary sources:
[Geodesic/NormedPlane/Minimal.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/Model/Geodesic/NormedPlane/Minimal.lean),
[Spreading/GuessingTightSetCutting.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/Model/Gaussian/Spreading/GuessingTightSetCutting.lean),
[Spreading/Contraction.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/Model/Gaussian/Spreading/Contraction.lean).

- A/Model/Geodesic/Basic.lean: `GeodesicFunctional` requires a between-points law on linear interpolations. `dist_eq_norm_sub` gives its translation-invariant seminorm. `IsHomogeneous` requires scaling of the actual functional, not merely its distances. `HasCurvature.eventually_norm_le` is a controlled quadratic transverse error for a nearly axial long vector, under the stated little-o curvature expansion. A/Model/Geodesic/Convexity.lean supplies refinement inequalities from weighted means; retain the common field, functional, sites, and geometry.
- `HasNonTreeFunctional.exists_norm_pos` (NormedPlane/Existence.lean) and `HasNonTreeFunctional.exists_isCurved_isMinimal`, `IsMinimal.isHomogeneous` (Minimal.lean) produce a suitable minimal curved observer; existence depends on compactness/limits and is not a finite search recipe.
- A/Model/Gaussian/Spreading/TightSets.lean: for a pointed spread with underlying weighted samples, `HasExponent S c` bounds **every** admissible message's told-S size by exp(P+c logCard). `IsTight S` means c = GHZ-rate(S) minus the mass coefficient. This defines a joint information bound, not a claim that marginal entropy is independent.
- `IsTight.or_hasExponent`: for a homogeneous functional, tight union R∪B, convex union, copies inside R, and union inside the parent region, either R is tight or B has exponent exactly the upper allowance GHZ-rate(B). The proof uses padding, guessing, shuffling and iterating a gain against a shared finite hash-cardinality budget. This is a useful **two-sided structural proof pattern**: failure of one local regime forces a precise alternate bound, rather than two independently guessed bounds.
- `exists_notMem_hasExponent_zero`: if copy rate is below the mass coefficient, a new point outside the copies admits exponent zero. Proof chooses a minimal convex tight compact set, finds small caps, uses a limit. `SpreadSizeLE.exists_update` preserves the joint bound when adding a new point at one deficient site of a finite family. `exists_spreadSizeLE` (Spreading/Main.lean) obtains a common full-rate compact spread via compactness.

For a discrete constructive application, identify the *actual* gain budget, finite object space, and restriction operations that reproduce the source hypotheses. Then derive a finite candidate net, quantitative positive margin or exact discrete bound, and a polynomial descent potential. Neither an arbitrary discretization nor an existential compact extremum guarantees a polynomially discoverable point. If a new point changes which messages are admissible, reprove preservation of the original support. If feasibility is not convex, do not assume averaging yields a feasible witness.

The triangle comparison `ghzRateOn_sub_gromovProduct_le` in A/Model/Gaussian/Spreading/Triangle.lean bounds the loss of spreading a compact body through a triangle via convex-hull containment and submodular rates. The related block lemma `size_mul_exp_le_size_refineByFibres_block` counts shared row/column information using a minimum of log rearrangement counts, not a sum of independent guessed reads. Use them where actual sample/weight, hull and homogeneous geodesic hypotheses hold. For exact planar spectral geometry use the independently identified ATG preprint theorem; do not identify every GHZ price in gln with Euclidean half-perimeter without an equality theorem.

## 5. Arithmetic, spectral and filtration views

- A/NonTreeFunctional/Tensor/Hull.lean: `ImagesInHull` keeps arbitrary local restriction images and a common bounded-mass test vector. It provides at most exp(e) comparison images and a bound with additive log allowance e. `ImagesInHull.trans` composes costs by adding log errors while multiplying image counts. This explicitly prices the number of intermediate alternatives; linear growth of log-cost is compatible with exponentially many representatives. `of_eq_sum`, `reposition`, `scale` require the indicated local maps and valuation.
- [Tensor/LogBounds.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/Tensor/LogBounds.lean): `mem_impliedBounds_of_forall_lt` derives an implied bound from strict comparison for **all** admissible functionals extending the given bounds (with the surrounding finiteness assumptions). This abstract duality is useful for proving optimality, but not an efficient membership or separation oracle. Do not replace a universal observer test by one convenient functional.
- A/Model/Geodesic/ValuedPoints/AdelicLogBounds.lean: `eventually_imagesInHull_of_subset` uses a finite priced family Y and positive epsilon to obtain, eventually in scale N, simultaneous products of length k <= N with log allowance epsilon*N and the mass coefficient. `productsInHull_scaleLogBound_of_rel` needs t>=0 and epsilon strictly greater than t times that mass coefficient. Keep the same family, same read maps, and all places; a changing family invalidates a pointwise eventual bound unless uniformity is established.
- [ModuloPrime/SpectralMeasure/Laws.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/Laws.lean): for an actual spectral measure on a mod-p Gaussian model, `filtration_leAlong_pow_mul`, `filtration_mono`, `restrict_pow` track shifts and restriction of p-adic digit profiles; `inner_filtration` identifies the filtration pairing with the sum of integrals of products of matching digit profiles. `inner_filtration_add` is additivity of this common spectral pairing. It is not a claim that an arbitrary constraint tensor is a spectral measure or that a nonzero integer coefficient stays nonzero in every characteristic. Establish the representation, prime choice, modulus/height and computable cost separately.
- [Foundations/Sections/HarderNarasimhan.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/Foundations/Sections/HarderNarasimhan.lean): actual parabolic structure, common jet matrix, integer-jump filtration, and section ranks. `dim_sections_of_two_mul_totalJumpBound_le` has the threshold e >= 2*totalJumpBound and exact dimension arithmetic; `dim_sections_eq_sum` reads one dimension as a sum of filtration steps. This can guide a discrete rank-ledger construction: prove a shared linear map, saturation and jump bound before transferring. A rank law on a linear flag does not by itself encode nonlinear support feasibility.
- A/Model/Gaussian/Rank/MatrixLayout.lean: `partitionAt_sideLayout` describes what each site actually reads, `size_arrayLayout_smul` and `arraySize_transpose` prove invariant relabelings, `arraySize_mul_le` charges matrix multiplication only with the required label-respecting hypothesis. Some stage formulas hold eventually along an ultrafilter; this is not effective uniform complexity. The reusable design principle is to check which labels survive a projection before attributing a cost saving.

## 6. Truncation and numerical stability

A/NonTreeFunctional/VertexReduction/Main.lean, `DiscModel.read_patchValue_eq`, uses exact capped degree projection: for a family of disc models with cap controlling total sites V and total exterior legs E, a leading cut-coordinate cap of floor(8V/G)+E suffices. The proof keeps cut count inside the coefficient, rather than summing separate seam maxima. A/NonTreeFunctional/VertexReduction/Truncation.lean, `DiscModel.norm_valueModOne_sub_le`, needs an actual rewrite certificate and a joint inequality 2*M*cap(1)+3*beta*cap(0)<=beta*V, with t>=2 and beta>=t^4. Its norm error is 2^(card I)/2^V. This is not the same as coefficientwise exactness or a polynomial selector bound.

For an integer coefficient or binary feasibility readout, a sufficiently small **absolute, correctly normalized** error may certify recovery by rounding. If the output is scaled, account for the resulting precision; if the arithmetic is modulo a prime or modulo one, show the readout distinguishes the desired integer. The source's asymptotic truncation often keeps a *bounded exponent subfamily*, not the full original tensor. Before claiming a runtime saving, count actual coefficient bit lengths, number of exponent tuples, precision, alternative images, and the sizes of all retained interfaces. Exact modulo-prime evaluation alone cannot guarantee detection of a nonzero positive count divisible by that prime.

## 7. Related arithmetic-geometry entry points (source map only)

The broader repository provides useful comparators for definitions and candidate mechanisms. Do not turn a conditional or modeled result into a headline claim.

- [Results/Main.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean): actual proof bodies for `ramanujan_selberg`, `riemann_hypothesis_standard_and_pairs` (its conclusion includes Mathlib's root RH), `base_change_induction_strong_artin`, `purity_and_riemann_hypothesis`, `cusp_forms_equiv_irreducible_representations`, `galois_to_automorphic`, `automorphic_to_galois`, `hasse_weil_smooth_proper`, `riemannForMotives`, `grandRiemann`. Audit each separately. The Ramanujan/Selberg spectral bound is distinct from the definition/automorphic classification of the Selberg class. See `AutomorphicForms/GeneralLinear/Background/SelbergClass.lean`, `Results/Clauses/LFunctions/Growth/SelbergClassDefs.lean` and `SelbergClassMembership.lean`; the latter is a membership source, not automatically a characterization. The classical coefficients, functional equation, continuation and Euler product are not an axiom repair by themselves.
- [Results/Definitions.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Definitions.lean): `points_are_zeros_definition`, `shtukas_definition`, `periodRings`. Inspect `Motives/AbelianVarieties/Shtukas` and `GaussianModel/AllRanks/LefschetzLift` when looking for a geometric realization, exact tensor functor or sheaf/filtration lift. Their stated scope must be preserved; no unconditional absolute-shtuka theory in a different meaning follows just from the name.
- `Results/Clauses/Motives/HomologicalMotives/ChowMain.lean`, `motiveResult`: assembles correspondence-ring laws, Chow realization, pushforward, roofs and automorphy through its specified formal setting. `GaussianModel/Cohomology/Motive/HodgeRiemann.lean`, `PrimitiveProjectors.lean`, `CorrespondenceLaws.lean` are relevant for geometric positivity and projectors. They do not, on naming alone, prove that every rational (p,p) class on every smooth projective complex variety is algebraic. Check realization and rationality precisely.
- `GaussianModel/Cohomology/CommutingProjectors/JointLaw.lean`, `ExactOn.sup`: joint extension of exactness on submodules requires exactness on both summands and their intersection plus stability. `splittable_trials`, `correlation_two_eq_intersection_number` need actual commuting representations, regular windows and separation. `RemovingLines.lean`, `Signed.sub`, `Signed.exists_line`: signed projectors and actual norm-normalized fixed vectors enable rank-one subtraction, with covariance/sign conditions. An orthogonal rank-one resolution of a linear space is not a compatible discrete support selector. This is an approach for identifying a legitimate geometric bridge, not an automatic transfer to Hodge or a complexity result.

## 8. Application gate: what this atlas adds to an optimizer

1. Construct the actual legal embedded map and mark every local constraint, shared label, boundary read, and objective weight. A projection that creates nonplanar interactions needs its own proof.
2. Use the mass-priced division to locate irregular regions; retain the exact ordered-port responses and cut-marker ledger. Distinguish physical seam count, independent label rank, and assignment count.
3. Optimize local response and *joint correction* in one objective; use exact gluing, not independently chosen minima. If available, a common residual flow or rank identity may compress interface states without enumerating them.
4. Use the tight-region/alternate-bound pattern to test whether the leftover information can be paid globally: prove an inequality of the form strict gain OR a constructive, exact simplification that decreases a polynomial potential. Show both alternatives for the original inputs, with the appropriate source hypotheses. The source tight-set theorem is not already that statement.
5. Count candidate generation, row construction, seam state count, coefficient precision, all calls, and potential decrease. With bit size b, 2^b is exponential in b even if the geometry cost is O(b). Do not infer algorithmic lower or upper bounds from representational costs alone.
6. Report which source lemma supplies the decisive new step, what is missing without it, and what mathematical and algorithmic proof remains. In particular, approximating a global optimum to additive error E can solve an integer decision only when the certified interval does not straddle the target threshold. A multiplicative or o(n) error does not decide adjacent integer optima on all sizes.

This atlas is a reusable research input, not new proof credit. Keep project-specific results, experiments and unproved hypotheses in the child research ledger, not in the portable skill.

# Proof-closing mechanisms from GLN and the arithmetic tensor curve

Use this when the known reductions reach a hard universal implication, an
exact comparison, or a construction/attainment problem. This is a method
selection guide, not a list of open problems or a substitute for source
hypotheses. The source labels below refer to the pinned [ATC series](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026)
and the [GLN source](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451).
The recipes identify what the proofs actually construct or force.
The [source coverage map](proof-closure-source-map.md) locates techniques
by paper, GLN entrypoint, or supporting library family; use the obstacle
index for ordinary problem solving.

## Choose the next proof move

Start with the unpaid implication, not the nearest analogy. Use this short
routing matrix to pick one construction and, if needed, one complementary
mechanism. The detailed table below is searchable by obstruction.

| If the proof must... | Start here |
| --- | --- |
| force a global equality from an error term | [Common probe and zero-error propagation (3)](proof-closure-global-bounds.md#mechanism-3), [strict amplification (2)](proof-closure-global-bounds.md#mechanism-2) |
| find a witness rather than prove it exists | [Frame saturation (5)](proof-closure-joint-rank.md#mechanism-5), [rank plateau / improving block (29)](proof-closure-joint-rank.md#mechanism-29), [weighted basis (90)](proof-closure-joint-rank.md#mechanism-90) |
| charge many interacting choices without overcounting | [Amortized staircase (77)](proof-closure-joint-rank.md#mechanism-77) |
| control optimizer stability across many perturbation directions | [Joint chain refinement and Hessian trace (32)](proof-closure-joint-rank.md#mechanism-32) |
| recover hidden data from finite tests | [Nilpotent probe (21)](proof-closure-spectral.md#mechanism-21), [trace coordinates (68)](proof-closure-joint-rank.md#mechanism-68), [character separation (80)](proof-closure-spectral.md#mechanism-80) |
| go from approximate to exact, including denominators | [Fixed supply (1)](proof-closure-global-bounds.md#mechanism-1), [precision drops (56)](proof-closure-geometric-lifts.md#mechanism-56), [exact scaling law (78)](proof-closure-spectral.md#mechanism-78) |
| lift, descend, or glue a geometric object | [Cocycle obstruction (74)](proof-closure-geometric-lifts.md#mechanism-74), [support union (94)](proof-closure-geometric-lifts.md#mechanism-94), [defect and lift (93)](proof-closure-joint-rank.md#mechanism-93) |
| rule out failure using incompatible independent readings | [Two-chart kernel (10)](proof-closure-joint-rank.md#mechanism-10), [extra orthogonal direction (96)](proof-closure-joint-rank.md#mechanism-96) |
| bound the full cost of a search or reduction | [Finite candidate count (64)](proof-closure-global-bounds.md#mechanism-64), [explicit eliminant (85)](proof-closure-global-bounds.md#mechanism-85), [selector amplification (97)](proof-closure-global-bounds.md#mechanism-97) |

For transfer, a valid **three-line proof plan** names: (1) the actual
common object with its input hypotheses; (2) a source-style construction
that did not exist in the current proof (the extra witness, lift, separator,
or amortized charge); (3) the strict closing comparison and the original
consumer. Then prove the construction. Do not replace it with the claim
that its hypotheses must hold because the target would be true. If several
routes are already proved, keep their union and account for joint costs;
do not replace a successful route solely because another input is hard.

### Detailed obstruction index

| Current obstruction | Proof mechanism to try |
| --- | --- |
| Local proofs don't cover arbitrary joint inputs | [Zero-error propagation with a probe (3)](proof-closure-global-bounds.md#mechanism-3) |
| Approximate witnesses exist at unbounded sizes, cost uncontrolled | [Fixed-supply word amplification (1)](proof-closure-global-bounds.md#mechanism-1) |
| An exact identity has a persistent signed residual | [Shared signal, independent remainders (2)](proof-closure-global-bounds.md#mechanism-2) |
| Spectral/analytic invariant must be an integer | [Positivity in every finite rank (4)](proof-closure-global-bounds.md#mechanism-4) |
| Rank bound proved but actual full witness missing | [Frame-potential saturation (5)](proof-closure-joint-rank.md#mechanism-5) |
| Pairwise comparisons admit unrelated identifications | [Three-copy transport (6)](proof-closure-joint-rank.md#mechanism-6) |
| Error is nonzero but arbitrarily small | [Power amplification and endpoint cancellation (7)](proof-closure-global-bounds.md#mechanism-7) |
| Approximate spectral comparison needs exact equality | [Isolate atomic mass against a summable residual (8)](proof-closure-spectral.md#mechanism-8) |
| Later choices depend on earlier measurements | [Preserve a common history (9)](proof-closure-joint-rank.md#mechanism-9) |
| Positive support in one geometry must contradict another | [Two-chart sequential kernel elimination (10)](proof-closure-joint-rank.md#mechanism-10) |
| Every transformation leaves one bounded-index obstruction | [Simultaneous finite-field annihilation and admissibility repair (11)](proof-closure-global-bounds.md#mechanism-11) |
| An unmeasured residual persists under translations | [Separated states contradict compactness (12)](proof-closure-global-bounds.md#mechanism-12) |
| A small derivative gets hidden by averaging or discretization | [Threshold cumulative bounds (13)](proof-closure-global-bounds.md#mechanism-13) |
| Joint labels need one exact spectral readout | [Phase-radius code and moment recovery (14)](proof-closure-spectral.md#mechanism-14) |
| Aggregate estimates must reach a specific local input | [Fourth-corner transfer on one frame (15)](proof-closure-joint-rank.md#mechanism-15) |
| A violated exact recurrence would consume an unbounded resource | [Constructed gain on shorter lists (16)](proof-closure-global-bounds.md#mechanism-16) |
| A trace cannot see the defect | [Adjoint probe and exact precision correction (17)](proof-closure-spectral.md#mechanism-17) |
| Equal graded data do not split an extension | [Endomorphism defect and lift projections (18)](proof-closure-geometric-lifts.md#mechanism-18) |
| Relative multiplicative bounds do not control ratios inside one family | [Determinant-budget transfer (19)](proof-closure-global-bounds.md#mechanism-19) |
| Infinity of tensor constituents defeats individual descent | [Integral generator ring and actual cokernels (20)](proof-closure-geometric-lifts.md#mechanism-20) |
| Restricted boundary data hide interior modes | [Long nilpotent probe (21)](proof-closure-spectral.md#mechanism-21) |
| Several growth strata obscure exact coefficients | [Joint orthogonality and leading exponent (22)](proof-closure-spectral.md#mechanism-22) |
| A bad object would create too many small independent jets | [Common-window zero estimate (23)](proof-closure-global-bounds.md#mechanism-23) |
| Different spectra need one common identification | [Fiber permutation for all functional readings (24)](proof-closure-joint-rank.md#mechanism-24) |
| Different probes isolate an apparently different common constituent | [Bounded-intersection sunflower (25)](proof-closure-joint-rank.md#mechanism-25) |
| Finite-precision modules must produce an exact finite-rank object | [Elementary-divisor budget and maximal-degree obstruction (26)](proof-closure-geometric-lifts.md#mechanism-26) |
| Two geometric estimates appear incompatible but use different depths | [Offset-averaged common flag pairing (27)](proof-closure-global-bounds.md#mechanism-27) |
| Full rank must be attained jointly at every depth | [Cauchy mixing with binomial concentration (28)](proof-closure-joint-rank.md#mechanism-28) |
| Near-maximal row admits no obvious certificate | [Recursive block-tree rank defect (29)](proof-closure-joint-rank.md#mechanism-29) |
| Successive error correction multiplies previous losses | [Backwards tolerance scheduling with fresh-error separation (30)](proof-closure-global-bounds.md#mechanism-30) |
| Local invertibility must survive a long interval or circuit | [Short-window kernel control and polynomial graph lifting (31)](proof-closure-joint-rank.md#mechanism-31) |
| Need dimension-saving stability of an optimizer | [Common-refinement Hessian trace and spherical concentration (32)](proof-closure-joint-rank.md#mechanism-32) |
| Adaptive reveal eventually has tiny gain but persistent width | [Quadratic energy and repeated-reading contradiction (33)](proof-closure-global-bounds.md#mechanism-33) |
| A signed residual blocks extending a positive series | [Restore positivity with a known remainder (34)](proof-closure-spectral.md#mechanism-34) |
| A spectral divisor may differ on infinitely many frequencies | [Uniform residue energy then separate measures (35)](proof-closure-spectral.md#mechanism-35) |
| Different local contributors share one global frequency | [Independent phase marking and local reset (36)](proof-closure-spectral.md#mechanism-36) |
| Bad parameters could be hidden by global cancellation | [Construct a smaller-rank dual test (37)](proof-closure-spectral.md#mechanism-37) |
| Global incidence count must not overcharge components | [Disjoint subspaces plus finite crossing budget (38)](proof-closure-global-bounds.md#mechanism-38) |
| Pairwise readouts miss internal labels or unwanted sheets | [Dual block counting and subtract before induction (39)](proof-closure-spectral.md#mechanism-39) |
| Surjectivity needs a genuinely nonzero solution in an unknown subspace | [Fejer row–column norm separation (40)](proof-closure-spectral.md#mechanism-40) |
| A quadratic compatibility obstruction spoils lifting | [One exact chain contraction (41)](proof-closure-geometric-lifts.md#mechanism-41) |
| Filtered extension has hidden lower components | [Primitive commutator elimination and local quotient ledger (42)](proof-closure-geometric-lifts.md#mechanism-42) |
| Finite families admit comparisons but not yet one global map | [Compact orbit inverse limit (43)](proof-closure-geometric-lifts.md#mechanism-43) |
| A hypothetical obstruction puts a distribution under a hard cap | [Finite moment polynomial witness (44)](proof-closure-global-bounds.md#mechanism-44) |
| Linear gain survives locally but tails explode after scaling | [Two-input split retaining both costs (45)](proof-closure-global-bounds.md#mechanism-45) |
| Compatible quotient solutions lack joint representatives | [Lift before truncation with simultaneous kernel (46)](proof-closure-geometric-lifts.md#mechanism-46) |
| A section symmetry must fix a geometric place | [Pull back a recovered stabilized valuation (47)](proof-closure-geometric-lifts.md#mechanism-47) |
| Large spectral value is incompatible with gaps in an allowed set | [Tune, tensor-square, and force a forbidden interval (48)](proof-closure-spectral.md#mechanism-48) |
| An infinite family of supports varies with the input class | [Universal extension and evaluated least support (49)](proof-closure-geometric-lifts.md#mechanism-49) |
| Pairwise arrows do not determine which full diagrams can be recovered | [Joint path coefficient coalgebra (50)](proof-closure-geometric-lifts.md#mechanism-50) |
| An inverse should be one natural operation on all coefficient types | [Completed dual-basis kernel with exact multiplicity correction (51)](proof-closure-geometric-lifts.md#mechanism-51) |
| Low-rank tests and first extensions cannot detect longer interactions | [Bracket-length obstruction and detecting chain (52)](proof-closure-geometric-lifts.md#mechanism-52) |
| Finite precision character readings need integral recovery | [Kill invisible kernel then pay a logarithmic precision budget (53)](proof-closure-geometric-lifts.md#mechanism-53) |
| A finite coefficient class disappears when forgetting its primitive | [Framed Bockstein pair with exact coefficient maps (54)](proof-closure-geometric-lifts.md#mechanism-54) |
| Unweighted counting needs simultaneous moments or signed boundary terms | [Reserve-slot coding and moment-operator reconstruction (55)](proof-closure-spectral.md#mechanism-55) |
| A single sample per precision layer must determine lower data | [Newton-polygon drop budget (56)](proof-closure-geometric-lifts.md#mechanism-56) |
| Scalar tests cannot certify an integral nonsplit basis | [Construct integral lift before splitting (57)](proof-closure-geometric-lifts.md#mechanism-57) |
| Many extension classes need a smallest common carrier | [Coefficient coalgebra capacity via projective idempotents (58)](proof-closure-joint-rank.md#mechanism-58) |
| An auxiliary complement must yield an algebraic projection | [Construct Drazin projector then descend along modifications (59)](proof-closure-geometric-lifts.md#mechanism-59) |
| Two subspaces agree after different embeddings but no direct inverse | [Frobenius sandwich on finite-dimensional invariants (60)](proof-closure-geometric-lifts.md#mechanism-60) |
| A local integrality obstruction occurs at the coefficient prime | [Switch coefficient prime while keeping full local parameter (61)](proof-closure-spectral.md#mechanism-61) |
| An individual local simple must descend to an actual geometric carrier | [Conjugate-all-labels and induced carrier (62)](proof-closure-geometric-lifts.md#mechanism-62) |
| An exact transform must compose while preserving intermediate variables | [Prove equality on a detecting family then lift composition (63)](proof-closure-geometric-lifts.md#mechanism-63) |
| Several nonisomorphic candidates match all initial observations | [Orbit openness and Bezout finite adversarial test set (64)](proof-closure-global-bounds.md#mechanism-64) |
| Need determine all occupied degrees, not just Euler characteristic | [Koszul grade support and complete-intersection depth (65)](proof-closure-joint-rank.md#mechanism-65) |
| A comparison bimodule is too large to recover an actual map | [Ultrametric localization to a point-mass unit (66)](proof-closure-geometric-lifts.md#mechanism-66) |
| A finite word law must control arbitrary tuples over integral rings | [Integral homogeneous expansion with bounded active letters (67)](proof-closure-joint-rank.md#mechanism-67) |
| Trace tests at every coefficient order must imply actual matrix identities | [Fixed-denominator trace coordinates then precision reflection (68)](proof-closure-joint-rank.md#mechanism-68) |
| A missing relation might leave the same growth rate | [Forbidden subword and strict generating-series radius gap (69)](proof-closure-global-bounds.md#mechanism-69) |
| Orthogonal decomposition known only before degeneration | [Equality saturation of norm and inner-product budget (70)](proof-closure-joint-rank.md#mechanism-70) |
| Approximation must preserve support and geometric disjointness | [Multiplicative mesh with support and dominated convergence (71)](proof-closure-global-bounds.md#mechanism-71) |
| Independently feasible finite lifts do not share a frame | [Joint constructive parameter order with divisibility and padding (72)](proof-closure-geometric-lifts.md#mechanism-72) |
| Separately robust tests cannot be guaranteed on one stage | [Common robust test budget before choosing a geometric stage (73)](proof-closure-global-bounds.md#mechanism-73) |
| Locally compatible representation maps fail to compose | [Compute the obstruction cocycle from actual intertwiners, then split it (74)](proof-closure-geometric-lifts.md#mechanism-74) |
| The constituent orbit is not individually invariant | [Minimal invariant multiset plus a rank-bounded completion (75)](proof-closure-joint-rank.md#mechanism-75) |
| Analytic zero data has no geometric source | [Build a common graded witness from a split scene and transport joint moments (76)](proof-closure-geometric-lifts.md#mechanism-76) |
| Nested choices accumulate overlapping rank costs | [Exact conditional-rank slot and amortized staircase deficit (77)](proof-closure-joint-rank.md#mechanism-77) |
| Asymptotic near-invariance must become exact at every mark | [Turn finite averaged distance into an exact scaling law (78)](proof-closure-spectral.md#mechanism-78) |
| Different decompositions must give one canonical composite | [Block embedding with independent-splitting trace identification (79)](proof-closure-joint-rank.md#mechanism-79) |
| Averaging over cosets loses the desired label | [Separate a hidden induced character by differential coset tests (80)](proof-closure-spectral.md#mechanism-80) |
| Each field automorphism allows an intertwiner but bases vary | [Use one fixed cyclic vector to construct a field of definition (81)](proof-closure-geometric-lifts.md#mechanism-81) |
| A proposed global lift agrees only with local spectral descriptions | [Construct the composite representation and use power-sum recovery at matched places (82)](proof-closure-spectral.md#mechanism-82) |
| A factor of a spectral polynomial must be realized by a subquotient | [Use exact sequence multiplicativity and descend a marked constituent (83)](proof-closure-geometric-lifts.md#mechanism-83) |
| An operator has geometric displacement but no direct spectral estimate | [Show each summand trace zero by uniform support-shift nilpotence (84)](proof-closure-spectral.md#mechanism-84) |
| Need a bounded-degree nonzero eliminant in fewer variables | [Excess monomial dimension with a leading coordinate, then remove a common factor (85)](proof-closure-global-bounds.md#mechanism-85) |
| Separate local constructions do not generate the same chart algebra | [Generate a modification chart by ratios and retain all common function-field coordinates (86)](proof-closure-geometric-lifts.md#mechanism-86) |
| A desired component is mixed with arbitrarily deep off-weight errors | [Kill wrong weights on a stable quotient and glue all compatible functionals (87)](proof-closure-joint-rank.md#mechanism-87) |
| Vanishing in dual cohomology must imply primal homology vanishing | [Construct a separating dual cochain for the exact missed boundary (88)](proof-closure-joint-rank.md#mechanism-88) |
| A continuous arithmetic map could mix unrelated local factors | [Choose the coefficient place by compactness and multiplicative amplification (89)](proof-closure-global-bounds.md#mechanism-89) |
| Many bases available but coefficients must be jointly bounded | [Weighted determinant pivot certificate and prioritized annihilator complement (90)](proof-closure-joint-rank.md#mechanism-90) |
| A hard analytic root count can be transferred to simpler boundary equations | [Inject each marked root into a bounded set of transverse exit roots (91)](proof-closure-global-bounds.md#mechanism-91) |
| Separate coordinate field ranks cannot be added without conditioning | [Relative transcendence-rank chain rule from one actual independent set (92)](proof-closure-joint-rank.md#mechanism-92) |
| Sharp rank equality is known only on the total object or on simples | [Additive defect identity propagates equality and forces lifting (93)](proof-closure-joint-rank.md#mechanism-93) |
| Each known class has a support but the supports vary with coefficients and fields | [Take one finite support for all rational extension classes, then trace it down (94)](proof-closure-geometric-lifts.md#mechanism-94) |
| A finite-precision moving bound threatens to grow with precision | [Filter costly cofibers by index growth and exhaust from the highest occupied grade (95)](proof-closure-geometric-lifts.md#mechanism-95) |
| A nonsplit line is hidden in a joint arithmetic/spectral reading | [Recover one extra orthogonal direction after polynomial masking (96)](proof-closure-joint-rank.md#mechanism-96) |
| Finite record selection is only approximate and may blow up away from records | [Amplify an approximate selector by majority polynomials with explicit outside growth (97)](proof-closure-global-bounds.md#mechanism-97) |
| A global interpolation must absorb each new shell without modifying prior choices | [Delayed correction preserves existing exact jets while adding new labels (98)](proof-closure-global-bounds.md#mechanism-98) |
| A locally injective period frame is not globally injective | [Patch local free frames by idempotents until the generated ideal detects everything (99)](proof-closure-geometric-lifts.md#mechanism-99) |
| An actual decomposition contains an unwanted degenerate factor | [Exclude an entire finite-image summand by a fixed-vector spectral contradiction (100)](proof-closure-spectral.md#mechanism-100) |
| A joint tensor embedding could lose the individual geometric factors | [Glue products of projective coordinates and recover each factor using units (101)](proof-closure-geometric-lifts.md#mechanism-101) |
| A proof of a property needs another property at the same size | [Order two interdependent induction claims by an intrinsic complexity rank (102)](proof-closure-global-bounds.md#mechanism-102) |
| All lower-type contributions are paid but a global count may still vanish | [Isolate one exceptional weight in an exact nonnegative count (103)](proof-closure-global-bounds.md#mechanism-103) |
| Individually valid lifts may collide and overcount a common upper space | [Preserve multiplicities by proving injectivity of the witness index before summation (104)](proof-closure-joint-rank.md#mechanism-104) |

Before working on a new auxiliary object, state the exact target and the
first unpaid implication. Select a mechanism by its missing hypothesis,
not by its name. In the current work record write: **input**, **construction**,
**closing inequality / identity**, **coverage / cost**, **consumer**. Supply
at least one genuine new implication on the original objects. An alternative
formula for the target, a simulated small-case success, or a conditional
inequality whose only unpaid hypothesis is the target is not a closure.
If a mechanism fails, keep the exact failed hypothesis and resume at the
last paid step. Do not discard verified routes that previously worked.


## Read only the relevant detailed mechanisms

- [Global bounds, contradiction and amortized gains](proof-closure-global-bounds.md): 1, 2, 3, 4, 7, 11, 12, 13, 16, 19, 23, 27, 30, 33, 38, 44, 45, 64, 69, 71, 73, 85, 89, 91, 97, 98, 102, 103
- [Joint rank, selection, and stable projections](proof-closure-joint-rank.md): 5, 6, 9, 10, 15, 24, 25, 28, 29, 31, 32, 58, 65, 67, 68, 70, 75, 77, 79, 87, 88, 90, 92, 93, 96, 104
- [Spectral, analytic, and arithmetic detection](proof-closure-spectral.md): 8, 14, 17, 21, 22, 34, 35, 36, 37, 39, 40, 48, 55, 61, 78, 80, 82, 84, 100
- [Reconstruction, comparison, and geometric lifting](proof-closure-geometric-lifts.md): 18, 20, 26, 41, 42, 43, 46, 47, 49, 50, 51, 52, 53, 54, 56, 57, 59, 60, 62, 63, 66, 72, 74, 76, 81, 83, 86, 94, 95, 99, 101

Pick the primary mechanism from the table by the actual missing condition, not by the name of a conjecture. Read its full card and any genuinely complementary card. If none fits, audit the exact proof obligation before inventing a new method. Keep this index small; add new mechanisms to the relevant linked family with a stable next ID. The referenced source proof is evidence of how the method closes in its original setting; it does not establish that its prerequisites already hold in your project.

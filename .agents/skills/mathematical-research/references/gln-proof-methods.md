# General proof-design methods harvested from GLN

These notes extract **reusable mechanisms**, not a claim that the headline
results of GLN have been independently verified. The source atlas is pinned
to [constantterm/gln, commit 9924a353b78b2920c20fdf585ae0e302d6206451](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451).
Source statements and proof bodies were inspected; full kernel replay and
semantic auditing of their imported foundations were not performed.
The worked finite examples below are independently derived. Recheck the
source hypotheses before importing a theorem. A theorem about a rich
Gaussian field, a noncomputable choice, or an asymptotic tensor product
is not automatically a constructive finite theorem.

## Choose a mechanism by the obstruction

| Obstruction | Try |
|---|---|
| Uniform estimate has failed at different scales | Normalize a sequence of failures around a persistent extremum (1) |
| Existence was proved over a larger field | Descend a witness by base-linear projection (2) |
| Local defects threaten a global bound | Interpolation budget and cofinite control (3) |
| Many alternative cases or exceptional subsequences | Stabilize first, then descend a discrete parameter (4) |
| Algebraic constraint changes the tangent dimension | First-order relation replacement and elimination (5) |
| A spectral or arithmetic exponent is almost in a discrete grid | Pair opposite shifts and use the gap (6) |
| Independent constructions are supposed to agree | Separate existence, dense observation and uniqueness (7) |
| Shared settings are competing | Variance centre, commuting involutions, joint readout (8) |
| A basis or coordinate choice is expensive | Weighted pivot with a bounded potential (9) |
| A proof establishes existence but not an effective improvement | Quantify the Hall/alternating-path decrement (10) |
| Huge family of possibilities with a linear symmetry | Coordinate separation and effective rare-event bank (11) |
| Allocation with heterogeneous thresholds | Greedy threshold saturation and its dual (12) |
| Spectral assertion depends on minimal polynomial degree | Polynomial minor of powers (13) |
| Two exact local arguments fail to glue | Exactness on their intersection (14) |
| Geometry or a singular boundary obstructs all of these | Use the [ATG atlas](../../arithmetic-tensor-geometry/references/gaussian-model.md) and [absolute shtuka](../../absolute-shtuka/SKILL.md) at their precise scope |

Do not collect alternate names for the same open implication. Pick the
method that produces a *new* implication, write its consumer and test the
failure mode. A technique may justify an existence proof without giving an
algorithm, or give an algorithm only for its local subproblem.

## 1. Normalize counterexample sequences, not isolated violations

Source: [PCurvature/CircleEstimates/Main.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/PCurvature/CircleEstimates/Main.lean),
`Sys.Tame.three_circles` and `Circles.tinyJet_eval`.

The proof negates a **uniform** estimate on polynomial coefficients from
initial Taylor coefficients of a linear combination of a fundamental
matrix. It chooses successive violations with both the observation length
and the inverse admissible constant increasing. Each violation is divided
by a maximal-magnitude nonzero coefficient (its location is allowed to
vary), making every coefficient bounded by one and one coefficient exactly
one. The tiny-jet propagation theorem then makes all of those normalized
coefficients small. The same coefficient must be both one and strictly
smaller than one. Analytic propagation depends on tameness,
irreducibility, the actual system and all growth hypotheses.

**Use:** negate the exact quantifier order first; build a sequence carrying
all required thresholds simultaneously. Divide by a nonvanishing norm or
coefficient of the *same* witness. Keep the pinned extremum on record and
check that the desired inequality is homogeneous under this scaling.
Prove propagation on the normalized domain, including small degrees or
scales. Contradict the pinned value, not a heuristic limit tending to zero.

Example: for a fixed injective linear map A between finite-dimensional
normed spaces, a failed uniform lower bound produces x_j with
norm(x_j)=1 and norm(A x_j)<1/j. Compactness and continuity give
a limit x with norm one and Ax=0. If dimensions or A_j vary, compactness
and uniform injectivity are additional problems; this argument cannot be
repeated unchanged. For circle estimates or differential systems, a
two-radius or three-circle bound on the joint analytic function is not
automatically a bound on its independent coefficients; a zero estimate,
monodromy or a separating jet system must supply the bridge.

## 2. Descend a nonzero multilinear witness through linear functionals

Source: [PCurvature/Basic/LinearDescent.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/PCurvature/Basic/LinearDescent.lean),
`Fund.down_mul`, `Fund.down_derivative`, `Fund.exists_forms`,
`Fund.exists_down_det`, `linearIndependent_series_map`,
`isAlgebraic_series_map`.

For a field extension L/K, apply a K-linear functional L -> K
coefficientwise to a formal series. It commutes with multiplication by
K-series and formal differentiation. For a nonzero multilinear expression
over L with coefficients in K, expand the finitely many involved
coefficients in a K-basis. If every tuple of coordinate functionals
annihilated the expression, its joint expansion would vanish.
The source chooses one functional *per determinant column*, consistently
through all rows and coefficients, to preserve a nonzero determinant.
It also descends linear independence and algebraicity of mapped series.

**Use:** identify the operations linear over the base and the finite
multilinear nonvanishing witness. Choose projections jointly to keep that
witness nonzero. Preserve each equation using the same projection on all
occurrences of its variables; where the equation couples columns, first
prove the proposed separate projections respect it. For nonlinear
equations, a linear functional is not a ring homomorphism.

Example: a linear K-system solved over L can be descended by applying
a K-linear projection fixing 1 to all coordinates. If a two-column
solution matrix has nonzero determinant, multilinearity permits finding
base-linear projections on the two whole columns that preserve a nonzero
minor, provided columns solve independent K-linear systems. Picking a
different projection at every entry would not preserve a matrix equation.
A root of x^2-2 over Q(sqrt(2)) cannot be projected to a rational root:
that nonlinear condition is not preserved.

## 3. Turn bounded finite deficits into cofinite control

Source: [AbcConjecture/Foundations/HarderNarasimhan/SaturatedFamilies/LagrangeBound.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/HarderNarasimhan/SaturatedFamilies/LagrangeBound.lean),
`length_eq_eval_add`, `ev_mono`, `lagrange`,
`length_le_sum_length_eval`, `tendsto_length_iSup_eval`.

The source uses evaluation at distinct projective points and multiplication
by linear forms. A factor vanishing at one point is nonzero at another.
It controls a saturation/length budget by summing the evaluation lengths
on every finite test set. The final cofinite lemma uses nonnegative
deficits whose **every finite sum** is uniformly bounded.

**Use:** before counting exceptional sites, prove an exact local
restriction/evaluation identity and track kernel multiplicity. Build the
interpolation product that isolates sites, including its degree cost,
and exploit monotonicity to enlarge the degree for a finite family.
If d_s >= 0 and every finite sum of d_s is <= C, there are at most
floor(C/epsilon) sites with d_s >= epsilon for epsilon > 0.
This is a cofinite statement, not a rate in prime size, position or
enumeration order. The order of limits matters: first all finite subsets,
then the threshold. Signed sums with unbounded positive and negative
parts cannot be used as nonnegative budgets.

Example: polynomials of degree < r evaluated at r distinct points
over a field have an invertible Vandermonde matrix; kernel and rank
are exact. Weighted/site-specific constraints can be accumulated by
adding an evaluation functional only after checking its restriction to
the remaining kernel. Repeated points require jets with actual
multiplicities, not another independent evaluation. Application to
arithmetic heights must include denominator and place normalization.

## 4. Stabilize a large family, then descend a discrete obstruction

Source: [ZilberPink/Modular/PointCounting/LowerDescent.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ZilberPink/Modular/PointCounting/LowerDescent.lean),
`relationOrConstantChoiceOfTower_holds`, `L4_holds`. Also
[PointCounting/DivisorBound.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ZilberPink/Modular/PointCounting/DivisorBound.lean),
`divisor_bound2`, `G1b_holds`.

The descent refines an asymptotically large sequence of sets through
arithmetic patterns, stable local forms, frames and bounded-degree
relations. Every restriction must retain the definition of Big and all
earlier eventual properties. Contradict branches that would introduce a
new local form after stability has been chosen; obtain either a relation
on an entry subset or a constant choice on the same large subsequence.
In L4 the proof inducts down the number k of unresolved entries.
It iterates over a finite family of subsets on *one successively refined
sequence*, takes the maximum degree bound, and uses the same descent
hypotheses on the smaller k. It does not independently choose a
subsequence for each subset and intersect unrelated infinite sets.

**Use:** define largeness quantitatively, stable data and a discrete
measure beforehand. Establish that every refinement preserves largeness
and earlier equalities. In each branch either derive the desired bound,
decrease the measure or contradict a genuinely stabilized quantity.
Carry degree/height/error growth through each descent. Existence of
a large subsequence is not an efficient selector; iterating over all
subsets can be exponential when the dimension grows.

Example: if a sequence has counts >= c N^alpha and each stage partitions
it into at most M(N) classes, the largest class has size >= c N^alpha/M(N).
To claim unchanged exponent alpha, prove M(N)=N^{o(1)} for the total
of all refinements, not merely one. For finite choices and infinite
indices, choose a common nested subsequence; two arbitrary infinite
subsequences need not intersect. The divisor-bound ingredient illustrates
isolating finitely many small primes for constant factors and using
2 <= p^epsilon on the large-prime range before multiplying; never
multiply a worst-case small-prime loss across all primes.

## 5. Use a first-order relation to eliminate a variable, not merely a value

Source: [AbelianVarieties/EffectiveTheta/Descent/Induction.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbelianVarieties/EffectiveTheta/Descent/Induction.lean),
`simple_erase`, `fibre_power_of_simple`, `fibre_power`, with
`Descent/FibrePower.lean`, `ParameterRelation.lean`, `SmallForms.lean`.

The proof carries a set A of remaining parameters and a simple-system
property (zero equations and injectivity of the relevant tangent system).
A small nonzero polynomial relation vanishing on a fibre yields a relation
with nonzero partial derivative in some remaining coordinate, using the
source's first-order extraction. Replace the old equation at that coordinate,
erase it from A and prove that the remaining tangent space remains simple:
a tangent vector vanishes on the other coordinates, and the new nonzero
derivative forces the remaining one zero. If no such relation exists,
choose points avoiding every small relation using the exact density
hypothesis and derive the height inequality. Track the degree ladder
(step e iterated t times) and all accumulated constants.

**Use:** when an algebraic dependence is found, seek a nonzero
first-order witness and actually reduce the dimension of the live
parameter space. Record the new equation, pivot derivative and the
post-elimination tangent/reconstruction property. If all low-degree
relations are absent, use that stronger information in the alternative
case, rather than only counting them. Bound all degrees after
coefficient extraction and renaming.

Example: over characteristic zero, if a nonzero polynomial relation
vanishes at z, its least-order nonzero Taylor derivative at z has order
k>=1. A derivative of order k-1 vanishes at z and has a nonzero first
partial derivative there. One must justify derivative degree/height
effects and the permitted relation class; a derivative need not vanish
on the full original variety. In characteristic p, ordinary derivatives
of a pth power can all vanish. Use Hasse derivatives or an inseparability
argument instead of transferring the characteristic-zero step.

## 6. Pair shifts until arithmetic discreteness forces the endpoint

Source: [Functoriality/AdmissibleClasses/ExactLayer/Induction.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Functoriality/AdmissibleClasses/ExactLayer/Induction.lean),
`noTypeOneAtFinitePlace_holds2`, `temperedOfOneFinitePlace_holds2`.

The first argument pairs dual constituents using a symmetry of the
multiset, obtains a non-strict bound for every constituent and a strict
bound at a known zero-shift member, sums with the actual ranks and compares
with the dominance lower bound. The second argument uses two views of the
same nonempty exponent multiset shifted by plus and minus the same y.
The two discrete conditions force 4y to be an integer. The strict
bound on y leaves zero or endpoint cases; previous non-type-one results
exclude the nonzero cases. The source has extensive explicit lift,
good-place, dominance and local exponent hypotheses; this does not
independently certify the named global automorphic assertions.

**Use:** pair actual symmetric objects before averaging. Preserve
multiplicities, identify a guaranteed strict contributor and verify the
rank-weight sum. If two exact arithmetic conditions share a variable,
subtract to isolate it on its discrete grid, then apply a *strict*
analytic inequality. Analyze every surviving boundary value separately.

Example: x+y and x-y in (1/2)Z imply 4y in Z. If |y|<1/4 then y=0;
if |y|<=1/4 the cases +/-1/4 remain. An approximate integrality condition
needs an explicit error smaller than the gap. More generally if u_j<=b_j
all j, strict for one positive-weight member, then the sum is strict;
normalization or termwise separate limits may lose that witness.

## 7. Separate characterization by dense observations from construction

Source: [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Uniqueness.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Uniqueness.lean),
`eventually_exists_frobenius`, `eq_of_frobenius`, `representation_unique`.

Two continuous functions into a Hausdorff space that agree at all
relevant Frobenius observations outside finitely many places agree on the
whole group, using the density theorem under its actual number-field
hypotheses. Representation uniqueness then uses trace equality and the
appropriate semisimplicity/irreducibility theorem, not literal equality
of chosen matrices. The source distinguishes matching local invariants
from realization. See the absolute-shtuka skill for constructing a
common place system; do not infer existence from uniqueness.

**Use:** state the object, observation family, separation/density theorem
and precise equivalence relation. Prove continuity and Hausdorffness
where needed. Find a finite separating family if an algorithm needs one.
If constructing an object, show how it produces all observations, not just
that at most one such object exists.

Example: real continuous functions agreeing on Q agree on R.
Agreement at any finite set of rational points permits distinct
polynomials; no finite test is separating without a degree bound.
Matrices with the same trace can be nonconjugate; even equality of all
characteristic polynomials of a representation requires the proper
semisimplicity hypothesis to reconstruct it up to isomorphism.

## 8. Share one centre or invariant under commuting changes

Source: [GaussianModel/Ramanujan/Pigeonhole/ControlledFlags.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/ControlledFlags.lean),
`exists_centre`, `exists_products`, and
[SlotChoice.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/SlotChoice.lean),
`exists_shared`. The latter controls one shared flag and movement
errors across disjoint slots using commuting involutive operations,
a common class, splitting, mean and range constraints. The source uses
complete Gaussian fields and fresh sites. It is not a claim that arbitrary
discrete feasible sets admit a common invariant.

**Use:** when multiple settings differ, preserve a common centre and
bound the *total* movement rather than choose a separate optimum for
each setting. First check that actions commute on the actual object,
have the stated order, and preserve all invariants. In a finite vector
space over characteristic not two, commuting involutions J_i admit the
exact projector
`P = product_i ((Id + J_i)/2)` onto their joint fixed space.
Evaluate the product successively rather than expand the 2^k terms.
For a Euclidean family x_i, the mean b minimizes sum of squared distances:
sum ||x_i-z||^2 = sum ||x_i-b||^2 + k ||b-z||^2. Use an appropriate
variance identity for the actual metric; linearity of a discrete
representation is not automatic.

Example: for sign flips in disjoint coordinate blocks the projector
keeps exactly the jointly invariant coordinates. For two noncommuting
reflections their individual projections need not commute and their
product need not be idempotent. Averaging two integral feasible
assignments may give a fractional one; an exact rounding/recovery law
is required before using it to obtain an integral witness.

## 9. Choose a priority basis by weighted determinant pivots

Source: [ForMathlib/LinearAlgebra/Determinant/MaximalDeterminantBasis.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/LinearAlgebra/Determinant/MaximalDeterminantBasis.lean),
`Module.exists_basis_subfamily_weighted_repr_le`,
`Module.exists_linearIndependent_weighted_coeff_le`.
The source maximizes weighted determinant over a finite family of bases.
The ratio under a single column replacement is the coordinate of the
incoming vector times the ratio of weights; an extremal basis bounds
all weighted coordinates. The finite maximum is not a polynomial search.

**Constructive finite variant:** clear denominators of rational columns
and positive rational weights jointly (equivalently absorb each weight
into its column). Fix independent rows spanning the row space and start
with a nonsingular r-column minor. If a column replacement multiplies
its absolute determinant by more than 2, perform it. Integral
determinants start >=1, and if scaled entries have bit size <=B,
Hadamard bounds the determinant by
`(sqrt(r) * 2^B)^r`. Hence at most O(r(B+log r)) improving pivots,
with a polynomial scan of actual columns and exact coordinate arithmetic.
At termination every scaled coordinate has absolute value <=2.
For ordinary maximum-weight linear basis with trivial valuation use
matroid greedy; for exact maximum-volume basis over ordinary reals the
approximate local bound does not certify a global maximum.

Example: columns (1,0),(0,1),(8,1) in Q^2, unit weights; replacing
the first pivot by (8,1) multiplies the determinant by eight. All
remaining coefficients then have absolute value <=1. Signed-incidence
integer matrices have nonzero square minors that are powers of two up to
sign (peel a single nonzero row/column; each residual connected square
component is unicyclic, giving determinant 0 or +/-2). With integer
powers-of-two weights and after clearing denominators, any strictly
increasing pivot ratio is at least two, so the exact local <=1 bound
has a polynomial potential. This requires an actual signed incidence
matrix, including loops correctly. Do not assume arbitrary integer
minors have this gap.

**Limit:** a basis pivot need not preserve a pair, a nonlinear
constraint, or a geometric support. If needing block selection, prove
a jointly admissible augmentation and verify all costs on that block;
determinant potential bounds the count of successful steps, not their
availability. It cannot substitute for an efficient selection theorem.

## 10. Inspect the rate of a constructive improvement lemma

Source: [GaussianModel/MaassForms/RichFields/Hall/AlternatingPaths.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/MaassForms/RichFields/Hall/AlternatingPaths.lean),
`Good.paths`, `Good.improve`, `good`. The source constructs an object
uniform over its Test family. Fresh reordered factors give rank q*t and
an intersection of normalized rank t^q. For 0<t and 3<=q*delta
the improvement makes the error delta-t^q/q; the eventual theorem
iterates it. It relies on rich fields, packing, independence of fresh
sites and noncomputable selection. No finite algorithm is asserted.

**Rate audit:** let a proposed finite application have size m and
normalized t=1-d/m, with 1<=d<=m/2. To reach delta<1/m, take q=3m
while delta>=1/m. Since log(1-d/m)>=-2d/m, t^q>=exp(-6d), hence
each decrease >=exp(-6d)/(3m). For constant d this is inverse
polynomial, and for d=O(log m) still inverse polynomial. For fixed
t away from 1 the same rule is exponentially slow at that scale.
If d=1, (1-1/m)^m>=1/4 for m>=2 improves the bound to 1/(192m).
This is a progress-clock calculation conditional on realizing the
actual improvement with those parameters. It does not materialize
the independent factors in polynomial size or prove that a finite
input supplies the source's Good object.

**Use:** express the progress step with its parameters and exact
normalization. Convert the final accuracy requirement to actual
integer or real gap. Bound both progress count and construction cost,
including fresh copies, output sizes, coefficient precision and the
time to find the next step. If the progress term is tiny, investigate
whether the original normalized rank/defect ratio is near one, or
whether an alternate exact contraction pays the remainder.

## 11. Compress only the right choice space; replace a rare-failure product

Source: [ForMathlib/Combinatorics/SymmDiffClosed.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/Combinatorics/SymmDiffClosed.lean),
`Finset.exists_two_pow_card_le_of_symmDiff_mem`. In a nonempty
finite symmetric-difference-closed family, a nonzero coordinate
splits the family into two equal halves by translation; recursively
keep the zero half. At most log2 |family| coordinates hit every
nonempty member and distinguish any pair. For a binary linear code,
Gaussian elimination finds such coordinates equal in count to its rank.
This is powerful when the ACTUAL residual differences are closed and
rank is logarithmic in input size; a feasible family of nonlinear
supports need not be closed.

A separate polynomial-bank variant is inspired by the fresh-factor
survival rate in section 10 and the explicit random permutation variance
in [GaussianModel/Ramanujan/Pigeonhole/RandomBijectionVariance.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/RandomBijectionVariance.lean).
This is an independent finite deduction, not an imported theorem.

Suppose m>=2, q<=3m, each slot has m possible labels, and for a
fixed (possibly unknown) witness at most one label per slot is bad.
The bad labels are fixed before a sequence is chosen. Build a field
of power-of-two size P with 8m<=P<16m, evaluate every polynomial of
degree <=18 at q distinct points, and map each field value to one of
m almost equal bins. This deterministic bank has at most (16m)^19
rows and is independent of the unknown bad labels. Any <=19 slots
are independent; each failure probability p_i<=9/(8m) and total
lambda<=27/8. Under full independent sampling,
product(1-p_i)>=2^-14: for 0<=p<=9/16, concavity gives
log2(1-p)>=-4p. The odd 19-term Bonferroni lower sum differs from
the full product by at most the sum of 20-fold intersections, bounded
by lambda^20/20!<4^20/20!<2^-20. The terms through 19 agree on
the finite bank by independence. Therefore some row avoids every
fixed bad label. If q<20 the complete expansion is exact.
Constructing the field by searching irreducible polynomials of
degree log2(P) also has a polynomial bound in m.

**Use:** derive actual rare failures from the original arithmetic or
combinatorial mechanism. If the events are fixed sparse forbidden
specializations, this method can replace an exponential product
without knowing their positions. For events depending on several
coordinates, account for required joint independence and overlaps.
A sequence of history-dependent bad choices or many constant-probability
Boolean failures is not covered. Neither large rank nor positive
expected score alone proves any successful configuration exists.
An algorithm must also evaluate each row and recognize a valid output
in polynomial time. This bank is one option; simple field-degree
root avoidance is preferable when a single low-degree polynomial
contains every bad specialization.

## 12. Greedy saturation only after establishing the exact exchange law

Source: [GaussianModel/AllRanks/EntryTimes/HodgeClassCombinations/GreedySelection.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/EntryTimes/HodgeClassCombinations/GreedySelection.lean),
`exists_greedy`, `Estimates.exists_comb`.

The finite selection lemma fills nonnegative capacities with total
budget at most k, choosing in increasing threshold T order. Its
certificate is one cutoff, saturating before the cutoff and allowing
partial fill there. It equates the cutoff's positive-part objective
and the selected linear objective, using the same selected weights.
Later applications require separated atoms, summability, local
domination and all the size hypotheses.

**General finite variant:** maximize sum score_i*x_i subject to
0<=x_i<=cap_i and sum x_i<=k, with nonnegative scores. Sort
scores decreasing, fill until k or all positive capacities filled.
Exchanging a small allocation from a lower-score filled item to a
higher-score unfilled one never decreases value, so the cutoff is
optimal. The dual formula is
`min_{z>=0} [ k*z + sum cap_i*max(score_i-z,0) ]`.
At the cutoff, primal and dual values agree. Use it when the original
budget is truly separable; independent "best" values cannot be
combined if choices share a dependency or a required relation.
For integral unweighted units the same construction works; general
item sizes, conflicting choices or overlapping capacities may instead
require a different joint optimizer.

## 13. Replace a spectral claim by a finite nonzero polynomial certificate

Source: [ForMathlib/LinearAlgebra/Spectrum/MinimalDegree.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/LinearAlgebra/Spectrum/MinimalDegree.lean),
`finrank_adjoin_singleton`, `le_minpolyDegree_iff`,
`minpolyDegree_map`, `exists_isHomogeneous_forall_minpolyDegree_le`.

For an n by n matrix A over a field, the algebra generated by A has
dimension d=deg minpoly(A). Its first d powers I,A,...,A^(d-1)
are independent. Flatten each power into a row; d independent rows
give one nonzero d by d minor. The same minor for a variable matrix
is a homogeneous polynomial of degree d(d-1)/2 <= n^2 because
its row i is homogeneous of degree i. Wherever the minor does not
vanish, the minimal polynomial degree is at least d. The source
establishes this polynomial certificate and invariance under
injective field maps, not a claim about any noninjective reduction.

**Use:** if dealing with spectral complexity or a precise exceptional
locus, express the relevant operator invariant by a finite rank test
before estimating eigenvalues or taking limits. Compute the actual
powers and a pivot minor. Nonvanishing is a concrete open condition,
and for rational/integral matrices can be preserved under reduction
at primes not dividing the cleared numerator and denominators.
A polynomial certificate may establish an exact useful condition
without choosing a full eigendecomposition or writing an exponential
tensor power. Count number of powers and bit growth on the original
input. Recover the minimal polynomial via the first linear relation.

Example: for the diagonal matrix diag(1,2,3), I,A,A^2 evaluated on
the three diagonal positions give a Vandermonde minor of determinant
2. In characteristic 2 that particular certificate vanishes and
the minimal degree drops; in characteristic 5 the certificate
survives. For Jordan blocks, eigenvalue count alone may understate
minimal polynomial degree. A large minimal polynomial is not a
lower bound on arbitrary computation time; the consumer must be an
actual spectral, algebraic or rank implication.

## 14. Glue exactness by repairing the shared intersection first

Source: [GaussianModel/Cohomology/CommutingProjectors/JointLaw.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Cohomology/CommutingProjectors/JointLaw.lean),
`ExactOn.sup`, `ExactOn.image`, `splittable_trials`.

The proof of ExactOn.sup is more useful as a general technique than
as a name to invoke: split a joint cycle into x+y in two stable
subobjects U,V. Their differentials are negatives of one another,
so the error lies in U intersection V. Solve the shared error inside
the intersection first. Subtract the correction from x and add it
to y, preserving their sum; the two repaired pieces are now separately
closed, and their local preimages can be added. The actual GLN
statement also requires the WindowAlgebraModule stability and
exactness properties on the relevant ambient test. Further image
and splittable-trial arguments require pure maps, commutation,
regular windows and separation.

**Use:** when two regions, categories or proof models are each exact,
do not just sum their independently optimal results. Write the
defect of their seam as one shared object, prove it is in the
intersection and solve it there with actual hypotheses and a bound
on the correction. For finite linear complexes the correction and
local solves can be Gaussian elimination on actual boundary data.
For nonlinear feasible sets or integral lattices, a real-linear
correction can leave the domain; prove exact membership and
denominator/congruence control.

Example: let d send two degree-one basis vectors u,v to one
degree-zero vector w, with no degree-two terms. The subcomplexes
on (u,w) and (v,w) are individually exact, but their intersection
is w alone, not exact; their sum has the cycle u-v that is not a
boundary. Thus separate exactness does not give joint exactness.
The relevant intermediate target is exactness (or a priced
obstruction) of the interface, not repeating the two local proofs.

## Reporting and integration

A successful use of a method names (i) the original claim and
hypotheses, (ii) the exact imported mechanism, (iii) its independent
finite or analytic translation, (iv) what new proof obligation is
discharged and what still remains, and (v) the cost of choosing the
witness when effectivity matters. A progress rate, compact
representation, cost functional, nonconstructive basis existence and
efficient optimizer are different theorems. Use the method to advance
the user's actual target, not to invent a separate research problem.

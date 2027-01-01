# Langlands as a research architecture: arithmetic, geometry, and spectra

This is the application-oriented companion to [GLN proof methods](gln-proof-methods.md).
It teaches how to use the *correspondences themselves*, not merely proof tactics
extracted from one implementation. Use it when an arithmetic quantity may be
read as geometry, representation data, or a spectral observable, or when two
different problems appear to share an L-function or a symmetry.

For the December 31, 2026 arithmetic tensor curve series, use the
[paper index](../../arithmetic-tensor-geometry/references/tensor-curve-series.md)
and [comparison checks](../../arithmetic-tensor-geometry/references/tensor-curve.md).
Check these results before treating a case below as open. In particular,
distinguish the local conjugacy question in X, the cycle image on a fixed
variety in XVI and numerical period comparisons in XXIX.

The Langlands program is a network of precise conjectures and theorems, not
one universal proof principle for all mathematics. Its various versions have
different base fields, categories and hypotheses. Do not call the anonymous
GLN release accepted mathematics on the basis of declaration names or a
claimed successful Lean check. Use the built source's exact declarations and proofs as research tools
now; a fresh independent replay of the entire release is not a prerequisite
for extracting a method or applying a theorem whose actual hypotheses and
conclusion match the target. Record the build status as reported or verified.
A claim matching a standard external conjecture still requires the precise
statement translation. In particular, a GLN headline
claim is not a license to assume the corresponding classical statement.

## 1. Organize the search around the correspondence diagram

For a number field F, a prime v of good reduction, a compatible Galois
representation rho_l, and an automorphic representation pi of GL(n) over
the adeles of F, the desired common local object is the characteristic
polynomial of the Frobenius conjugacy class. Match it to the Satake (or
Weil–Deligne at bad places) parameter, with an explicit common normalization.

```text
algebraic variety / motive
    | realization and comparison
    v
compatible Galois representations ------ reciprocity ------ automorphic representations
    | local Frobenius / inertia                             | Hecke / local parameters
    +------------------- common local polynomials ----------+
                                |
                             Euler product
                                |
               analytic continuation, functional equation,
               poles, zero bounds, moments, special values
                                |
                    inverse arithmetic or geometric statement
```

A problem can enter from any node, not just number theory. Do not assume
every node is realized by an arbitrary family of polynomials. The useful
direction is the one that supplies *new* control on the first open arrow.
For example, proving equality of good local factors gives equality of the
partial Euler products wherever both converge absolutely; a full completed
identity also requires the ramified and infinite factors. A global existence
theorem is needed to produce the other representation. Strong multiplicity
one, when applicable, supplies uniqueness, not existence. Neither one is
an algorithm for extracting a representation from incomplete eigenvalues.

Primary guide: [Langlands, L-functions and automorphic representations](https://publications.ias.edu/book/export/html/65);
[Functoriality and reciprocity](https://publications.ias.edu/node/452).
For any particular transfer, consult the actual theorem used, not this
diagram as a citation.

## 2. Route a new mathematical problem to a useful arrow

| What obstructs the proof? | Seek this Langlands mechanism | Required payoff |
| --- | --- | --- |
| Character sums, residue bias, primes in progressions | GL(1), class field reciprocity, Fourier/character decomposition | Exact character sum; control all relevant conductors and ranges |
| Coefficients from algebraic varieties over finite fields | Cohomological Frobenius, purity, trace formula, motives | Exact finite-field point/trace identity, including alternating signs |
| Arithmetic series with unexplained functional equation | Identify standard, Artin, Rankin–Selberg or motivic L-function; converse theorem | Completed matching factors with the correct gamma factors, conductor and normalization |
| Products/correlations of coefficients or shared local data | Tensor, symmetric/exterior power, adjoint, base change, induction | Actual functorial lift or control of its poles/moments, not separate coefficient bounds |
| Spectral distribution, eigenvalue gap, periodic orbit counts | Trace formula, test-function selection, representation decomposition | Geometric and spectral sides with one common test; quantitatively isolate desired spectrum |
| Family equidistribution over primes, independent arithmetic systems | Joint monodromy/Sato–Tate, connected components, common quotient | Prove joint group or calculate its shared factors before averaging |
| Rational or algebraic cycles, special L-values, rank | Motivic projectors, realization maps, periods, regulator/intersection pairings | Algebraic realization of the required class, or exact nonvanishing/rank formula |
| Gluing local solutions into one geometric object | Hecke modifications, shtukas, descent, categorical gluing | Common object, compatibility and obstruction computation |
| Gauge or duality equations, topological invariants | Geometric Langlands, Langlands dual group, categorical and electric–magnetic duality | Precise source/target categories or observables and a justified duality |
| Finite discrete search with incompatible choices | A finite analogue of a common parameter, convolution algebra, or exact geometric/spectral trace | Prove correspondence and polynomial construction/recovery; no automatic complexity consequence |

Choose the arrow by the needed conclusion, then check whether the
input supplies its hypotheses. If it doesn't, explicitly attack the bridge
or use a genuinely proved special theorem in the original domain. The full
domain and complements remain mandatory.

## 3. Turn Frobenius/Hecke alignment into exact finite arithmetic

Write the local polynomial as

$$
P_v(T)=\det(1-T A_v)=\prod_{i=1}^{n}(1-\alpha_{v,i}T).
$$

At good places A_v may be a Frobenius action, a normalized Satake parameter,
or a concrete operator proved to represent one. The exact formal identity

$$
-T\frac{P'_v(T)}{P_v(T)}
  =\sum_{j\ge1}\operatorname{tr}(A_v^j)T^j
$$

keeps arithmetic, spectral traces and determinant coefficients attached to
the same object. In characteristic zero the first n traces reconstruct
P_v by Newton identities; over characteristic p <= n, avoid division by
non-units and use polynomial determinant/characteristic polynomial directly.
This is a finite constructive bridge for *each known matrix*, not a
certificate that an arbitrary local family comes from a global representation.

Example: for an elliptic curve with good reduction over F_q, the standard
cohomological count gives #E(F_q)=q+1-a_q and
P(T)=1-a_q T+qT^2. The trace sequence t_j of powers satisfies
t_0=2, t_1=a_q, t_j=a_q t_(j-1)-q t_(j-2), and
#E(F_(q^j))=q^j+1-t_j. This illustrates how finite arithmetic counts can
be replaced by a degree-two recurrence. Hasse's bound |a_q|<=2 sqrt(q)
comes from a separate theorem, not the recurrence. For higher dimension
track all cohomological degrees, compact support and signs, and the correct
weight normalization.

Distinguish three analytic questions: continuation/functional equation;
location of zeros; special values. They are not equivalent. In particular,
local temperedness (absolute values of normalized good-place parameters
equal one for a tempered unramified GL(n) representation) controls the
Euler factors; it does not prove global RH by itself.

## 4. Use functoriality for *joint* correlations, not parallel estimates

A representation r of the L-group transports local parameters by r(A_v).
For GL(m) and GL(n), the tensor-product local parameters have roots
alpha_i beta_j, and therefore

$$
\operatorname{tr}((A_v\otimes B_v)^k)
   =\operatorname{tr}(A_v^k)\operatorname{tr}(B_v^k).
$$

The exterior power trace is an elementary symmetric polynomial in
the eigenvalues; symmetric powers give other explicit polynomial
statistics. These are exact finite linear-algebra identities. Functoriality
is the additional global existence of an automorphic representation realizing
the transformed data. Never infer it from the local tensor formula alone.

Use Rankin–Selberg when the desired moment is a product or square of traces.
With normalized Satake parameters on a common good-place domain, the
contragredient supplies inverse eigenvalues, not arbitrary conjugates;
conjugation agrees with inverse on a unitary compact normalization.
Then squared trace is the tensor trace of the parameter with its dual.
Identify invariant subspaces, poles and residual terms before applying
a prime average or a contour shift; a formal Euler product alone cannot
justify convergence, zero-free regions, or a uniform remainder. Remember
that the tensor rank is mn and symmetric power dimensions can grow with
order. Count arithmetic precision, degree and evaluation cost if this
becomes a computational method.

GLN source map at commit 9924a353b78b2920c20fdf585ae0e302d6206451:
[`Functoriality/TensorProducts/Statements/TensorProducts.lean`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Functoriality/TensorProducts/Statements/TensorProducts.lean)
defines `TensorAll`, `TensorProductsAdmissible`, and
`FunctorialityWithTensorProducts`. TensorAll quantifies two cuspidal
representations and a global rank-product realization with the same local
tensor family; the admissible version also quantifies local Langlands data
and soluble-tower admissibility. Expand these conditions before attempting
a consumer. This is the place to inspect actual global tensor existence
rather than use a finite determinant merely as an analogy.

## 5. Trace formulas: geometry and spectra with the same test

The transferable principle of the Arthur–Selberg trace formula is that a
spectral decomposition and a geometric decomposition compute the same
appropriately regularized trace. To design an attack:

1. Specify the group, quotient, measure, representation and test algebra;
   check trace-class/discrete-spectrum/regularization hypotheses.
2. Choose a test whose spectral response is nonnegative, or whose signed
   terms have an exact cancellation. Prove its support, normalization,
   and desired eigenvalue or weight sensitivity.
3. Write the geometric side with the same test and multiplicities. Preserve
   stabilizers, volumes, orbital integrals, and noncompact/continuous terms.
4. Get an independent estimate or computable exact identity on one side,
   and push it to the desired arithmetic/spectral side. For a family,
   all conductor, volume and smoothing errors must be uniform.
5. If a test approximates an indicator, quantify both approximation errors;
   an upper bound for a smooth average is not an exact extraction of a
   discrete witness.

Finite model with no unproved automorphic prerequisite: let a finite group
act unitarily on V through R. The operator

$$
Q=|G|^{-1}\sum_{g\in G}R(g)
$$

is the projector onto invariant vectors. By the representation law it
squares to itself, and its trace is the invariant dimension. A weighted
character projector isolates an isotypic part by character orthogonality.
The theorem pays an average over the whole finite group as written; on
large groups one must find an efficient algebraic factorization for
algorithmic use. A graph adjacency trace is another exact example:
tr(A^k) counts closed walks for an unweighted adjacency matrix. It is not
the number of simple cycles, independent sets or feasible labeled choices.
Prove any extraction identity and its evaluation cost before asserting
that the trace resolves a discrete optimization.

Sources: [Langlands, problems in the theory of automorphic forms](https://publications.ias.edu/book/export/html/2617);
[Arthur–Selberg context from the IAS account of Langlands's work](https://www.ias.edu/ideas/modern-mathematics-and-langlands-program).

## 6. Joint arithmetic statistics; keep common group factors

When studying several arithmetic sequences, form the joint representation
before taking limits. Marginal Sato–Tate distributions do not establish
joint independence. The Zariski/compact monodromy subgroup of the product
may be a proper subgroup, and common characters, central kernels, twists,
or isomorphic constituents create correlations. Under actual joint
equidistribution, a limit of a product of class functions integrates over
that joint compact group, not over separate groups unless independence is
proved. For finite groups the same fact is an exact statement about the
image of a homomorphism.

Example: for two copies of one nontrivial irreducible unitary
representation of a compact group, each character mean is zero, but
the mean squared character magnitude is one. The joint image is diagonal;
pretending independent factors would give zero. Conversely, a proved
product image with product Haar measure gives factorization by Fubini.
Use this to distinguish genuine cancellation from lost correlation.

GLN source:
[`Results/AllFields/SatoTateIndependence/Statement.lean`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/AllFields/SatoTateIndependence/Statement.lean).
`Agree` carries common finite Galois field, Frobenius conjugacy law,
character/Haar transport and aligned conjugations; `TwoGroups`
quantifies simultaneous parameter families and a rigidity condition on
their joint central isogeny kernel. Inspect the associated proof and
definitions before interpreting this as independence of any arithmetic
sequences. It is an example of the *shared quotient* approach.

## 7. Motives, Hodge and Tate, rational points and special values

A motive organizes the different cohomological realizations and their
tensor operations. The useful research procedure is:
- construct an actual algebraic correspondence or idempotent projector;
- check its action on realizations, ranks, weights, pairing and all relevant
  primes together;
- identify the resulting Euler factors and resulting automorphic object;
- invoke an analytic theorem only in its earned domain;
- return to the original geometric cycle, period, or arithmetic rank.

A rational Hodge class is not automatically a cycle because it lies in
a compatible representation or a correctly normalized eigenvalue space.
The Hodge conjecture still requires a surjectivity statement for the
algebraic cycle class map. Likewise a Tate invariant must be realized by
the required algebraic cycle, not just matched by dimension. BSD requires
the connection of the order of vanishing to Mordell–Weil rank and, in the
strong version, the leading term to arithmetic invariants. Analytic
continuation or a functional equation does not discharge this comparison.

For a concrete motivic transfer, use the elliptic modularity pattern:
compare Frobenius traces at good primes with Fourier/Hecke eigenvalues
of the weight-two form, match completed L-functions, then apply an
appropriate theorem for a special value or derivative with all its
hypotheses. Do not infer the full BSD assertion simply from modularity.
The same caution applies to general motives.

GLN source:
[`Results/AllFields/ProperMotives/Statement.lean`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/AllFields/ProperMotives/Statement.lean).
`Motives` requires a correspondence with idempotent action in every
specified realization and then an automorphic motive; `Twists`,
`TateTwistSubquotients`, and `GoodReduction` separately quantify
cohomology, completions and good-reduction conditions. Their existence
and interpretation are distinct proof obligations. The
[`Results/Fronts/TransfersAndConsequences.lean`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Fronts/TransfersAndConsequences.lean)
front records named claims about strong Artin, finite-extension transfer,
de Rham/arithmetic comparison, semisimplicity, compatibility and
weight-monodromy. Follow each to its formal definition and proof dependencies:
a title is not the standard theorem statement and does not certify it.

## 8. Geometry, categorical correspondence, and mathematical physics

For function fields, the shtuka method geometrizes Hecke operations and
Frobenius using a moduli space of bundles with modifications. The
cohomological operators furnish simultaneous parameters; their relations
matter, not isolated local responses. Read
[Lafforgue's ICM account](https://vlafforg.perso.math.cnrs.fr/files/cht-ICM-lafforgue.pdf)
for exact scope and distinction between constructing parameters and
converse results. For number-field analogues and GLN's Gaussian
invariant-field construction, use the [absolute-shtuka guide](../../absolute-shtuka/SKILL.md);
do not conflate the two.

Geometric Langlands uses a categorical spectral side built from local
systems for the Langlands dual group and an automorphic side built from
sheaves or D-modules on a moduli stack of bundles. Correct singular
support and ramification conditions are essential; a simple equivalence
of arbitrary categories of sheaves is not the general statement.
See [construction of the functor](https://arxiv.org/abs/2405.03599) and
[multiplicity one](https://arxiv.org/abs/2409.09856) for the unramified
characteristic-zero proof series and its actual settings. A useful
method is to prove two local operations compatible with one common
global parameter, then use an equivalence only where its construction,
full faithfulness and essential surjectivity have been verified.
A graph, differential equation, or lattice is not automatically a moduli
problem to which these theorems apply.

[Kapustin and Witten](https://arxiv.org/abs/hep-th/0604151) relate the
geometric correspondence to a twist of four-dimensional supersymmetric
gauge theory and electric–magnetic duality. The useful implication
for mathematical physics research is to look for a rigorously matched
pair of algebras of observables and dual action on boundary conditions;
a mathematical duality in that model does not directly identify gravity,
prove a mass gap, or establish an experimentally valid Standard Model.

## 9. Worked transfer exercise: lattice counting and automorphic structure

For a positive definite integral quadratic form Q of rank d, the theta
series sum over x in Z^d of exp(2 pi i z Q(x)) encodes representation
numbers of Q. Under the actual modularity theorem with appropriate level,
character, weight and normalization, one can decompose into Eisenstein
and cusp contributions. This converts arithmetic counts into Fourier
coefficients of automorphic objects. Poisson summation on the original
quadratic form supplies a geometric/arithmetic transformation; it does not
by itself provide the strongest sharp-cutoff discrepancy bound.

For Q(x,y)=x^2+y^2 the exact identity
r_2(n)=4 sum_(d|n) chi_4(d) for n>=1 couples the arithmetic divisor pairs
and circle count. A Langlands-inspired route uses the theta/Hecke view to
identify coefficient correlations, while ATG/ETI retains the same radial
phase label on all divisors before estimating the discrepancy. To claim an
ATG improvement, identify a specific proved ATG cost or gluing mechanism
that controls the sharp signed phase sum and prove its constants match the
cutoff. Neither modularity nor RH for an associated L-function alone
settles the optimal circle error. This example illustrates choosing a
new analytic tool for the actual unsolved estimate, not renaming it.

## 10. Downstream theorem-generation: what the correspondences unlock

Choose the *consequence*, not merely another object bearing the same name.
Examples of useful chains to try, with precise missing steps:

**Prime splitting and prime gaps.** Decompose a conjugacy-class indicator in
a finite Galois group into irreducible characters. The primes with a chosen
Frobenius type are then controlled by the corresponding Artin L-functions.
If strong Artin is available for the actual representations, the
automorphic analytic machinery becomes available for the corresponding
standard functions; if the needed GRH and explicit formula are also
available, use the effective Chebotarev estimate on precisely that extension.
Track degree, discriminant, exceptional primes and the error as the field
varies. A bound for a fixed field cannot be inserted into a growing-modulus
sieve without uniform constants. For primes alone, even an RH-scale
square-root explicit-formula error does not guarantee primes in every
interval of square-root length by main-term dominance; log factors
and two-endpoint correlation still matter. For prime tuples, a marginal
prime-splitting statement does not remove the joint sieve/parity problem.

**Distribution of normalized eigenvalues.** For rank two with determinant
one and roots exp(±i theta), symmetric-power traces are the Chebyshev
polynomials U_j(cos theta). This follows by summing
exp(i(j-2k)theta) for 0<=k<=j. Use a polynomial approximation to an interval
indicator with controlled upper/lower tails; then estimate the finite list
of symmetric-power averages. The result is a distribution theorem, rather
than an isolated bound on a coefficient. Newton–Thorne's
[holomorphic modular forms II](https://arxiv.org/abs/2009.07180)
and [Hilbert modular forms](https://arxiv.org/abs/2212.03595)
are real examples of symmetric power automorphy with specific domains.
To turn such automorphy into an effective estimate, pay analytic
conductors and uniform bounds as j grows. Tensor multiple systems
before forming joint approximation polynomials; common monodromy
factors alter the limiting measure.

**Arithmetic geometry beyond a single curve.** Use a genuinely constructed
cohomological projector to isolate a motivic factor of a variety's zeta
function instead of estimating the whole alternating product. A proved
automorphic realization can transfer analyticity, functional equation,
and any available zero or coefficient bounds to that factor. For
finite-field point counts, use the exact trace sum; for rational points,
cycle classes, or Mordell–Weil ranks, identify the extra geometric
reconstruction theorem. A successful example of that extra bridge is
Gross–Zagier's height formula and Kolyvagin's Euler-system method in
analytic-rank-zero/one elliptic-curve settings: the arithmetic object
and height pairing matter, not just the existence of an L-function.
See [Gross's account of Kolyvagin's work](https://wstein.org/papers/bib/gross-kolyvagins_work_on_modular_elliptic_curves.pdf).

**Examine any claimed broad GRH transfer at the actual factor.** GLN's
[`Results/Clauses/LFunctions/GrandRiemannHypothesis`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/GrandRiemannHypothesis)
contains the statement and analytic steps. First map the target's Euler
product to the stated function class including shifts and bad factors.
Then check whether that theorem concerns zeros, poles, critical strips,
or bounds on the real part under actual normalizations. If independently
verified and applicable, it may unlock explicit-formula consequences
through established analytic tools. It is not a uniform theorem about
every Dirichlet series or every member of an arbitrarily defined Selberg
class. Keep conjectural and audited applications separate.
## 11. Audit a GLN-dependent application before spending on it

Source-specific release anchor: [constantterm/gln at 9924a35](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451).
The repository's README advertises broad number-field reciprocity,
Ramanujan/Selberg, GRH and motive results. These are reported claims,
not independently established here. Inspect `Challenge.lean` for the
formal headline statements; the modular source trees above expose
definitions and intermediate theorem names. Follow the exact theorem,
not just a name that resembles the classical conjecture. Check quantified
fields, representations, exceptional places, embeddings, cohomological
construction, normalizations, nonempty witnesses and noncomputable
definitions. For a final theorem or public claim, audit its relevant axioms and
dependencies with the pinned toolchain and prove the translation to
independently defined objects. For exploratory application, read the actual
local source and work with its stated theorem without requiring a whole-release
replay. Verify the specific dependency boundary when it matters to the result. In particular,
existence of a certified object is different from polynomial discoverability.

For each actual application record:

- Original quantified problem and first unproved implication.
- Both descriptions of the common object and the exact local observations.
- The map constructing it from every legal input and the comparison theorem.
- Which new theorem controls the needed quantity and the direction of transfer.
- Return map (including existence, integrality, positivity and all exceptions).
- What would falsify the bridge; if computational, total construction,
  evaluation, recovery, precision and uniform bit complexity.

Mark each arrow independently as proved, conditional, or open; keep
source claims distinct from the independently verified mathematics.
If no matching bridge exists, do not apply Langlands terminology to
an ordinary tensor or a spectral reformulation. Use the finite
proof-method library separately to seek the actual missing mathematical
argument. ATG applies only when its decisive cost theorem is genuinely used.

## 12. Relative Langlands: compare the constrained observables, not just whole spectra

The relative Langlands program brings periods and distinguished
representations into the correspondence. Its advantage for research is that
a constraint or a boundary condition may define the observable that must be
transferred, even when the ambient spaces have very different spectra.
For established examples see Sakellaridis,
[relative functoriality and functional equations](https://arxiv.org/abs/1801.03881),
[transfer operators I](https://arxiv.org/abs/1804.02383), and
[global relative trace comparison](https://arxiv.org/abs/1402.3524).
The last compares toric and Whittaker periods for PGL(2); it yields a proof
of Waldspurger's connection between toric periods and central L-values
in its stated setting. The general relative correspondence and arbitrary
trace-formula comparisons are not established by those examples.

Choose the original observable first: a period, simultaneous invariant,
boundary restriction, or a weighted average. Specify the homogeneous
space, subgroup, character and test algebra. Look for a transfer operator
matching orbital integrals on the geometric side and relative characters
on the spectral side. Prove the matching, account for stabilizer and measure
factors, then justify global summation. In examples where the transfer is
a Fourier-type integral transform, Poisson summation can supply the global
comparison independently of the original spectral estimates. For every
application identify the exact period or observable whose value answers
the original theorem. Never replace a relative trace by an ordinary trace
without proving the missing compatibility.

### An exact joint-invariance exercise

For a finite-dimensional complex unitary representation R of a finite
group G, and subgroups H and K, let P_H and P_K be the averages of R
over the respective subgroups. These are orthogonal projections. For any
linear operator T, cyclicity of trace gives

$$
\operatorname{tr}(P_H T P_K T^*)
   = \|P_H T P_K\|_{\mathrm{HS}}^2.
$$

Expanding the projections gives an exact geometric double sum over H and
K. A common mistake is to use positivity of this relative trace for T=I
as a certificate of a simultaneous invariant. The standard two-dimensional
representation of S_3 on the plane x+y+z=0 refutes it: H generated by
(12) fixes the line spanned by (1,1,-2), and K generated by (23) fixes
the line spanned by (-2,1,1). Their inner product is -3 and each squared
norm is 6, so the trace of P_H P_K is 1/4, while the common fixed space
is zero. The same positive relative quantity thus does not certify the
desired joint support.

The complete correction for any list of known orthogonal projections
P_1 through P_t is the positive operator

$$
D=\sum_{j=1}^{t}(I-P_j),
\qquad
\ker D=\bigcap_{j=1}^{t}\operatorname{im}P_j.
$$

Indeed its quadratic form is the sum of squared norms of the rejected
components, so vanishing forces every restriction jointly. Thus the
dimension of the common fixed space is the multiplicity of the zero
eigenvalue, not a product of marginal traces. Over a rational finite
representation with explicitly supplied projection matrices, exact
rational rank and kernel computation gives a constructive readout;
its bit bound must include the construction and sizes of the matrices.
The group averages themselves may be too expensive to form, and nonlinear
conditions need not be subspaces at all. For example, a union of feasible
linear charts is not generally one linear kernel. Do not turn this exercise
into a claim of polynomial optimization over arbitrary discrete supports.

### Use the comparison to create research, not terminology

- A hard period may be expressible as a central L-value on another side of
  a proved relative correspondence. Seek existing nonvanishing, moment,
  or subconvexity theorems at the exact conductor and family.
- A collection of local observables may have a common kernel or a shared
  representation. Use joint restrictions before taking traces, exploit
  simultaneous decomposition where the operators actually commute,
  and check multiplicities and reconstructibility before discarding data.
- A complicated spectral or geometric test may admit a simpler transformed
  test. Prove that the transfer preserves the quantity and error needed
  by the original goal, not just a related averaged invariant.
- If an application relies on GLN for a global correspondence, perform the
  statement and dependency audit in Section 11 before using it. If it relies
  only on the elementary finite projection identity above, say so; that
  is not itself a Langlands theorem or an ATG theorem.

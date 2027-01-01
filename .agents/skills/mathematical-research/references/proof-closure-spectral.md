# Spectral, analytic, and arithmetic detection

Read the [decision guide](proof-closure-mechanisms.md) first. These are source-traced mechanisms; apply their stated hypotheses and charge all costs in the receiving theorem. IDs are stable across the collection.

<a id="mechanism-8"></a>
## 8. Read exact atoms against a finite time-side error

[Paper II, `hecke:read`, `thm:comparison`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex).
Two known tempered pure point measures have equal masses if the Fourier
difference is a compactly supported distribution plus a finite measure.
Test every chosen frequency $b$ using $h_T(x)=T^{-1}e^{-ibx}\eta(x/T)$,
where $\eta$ is smooth supported in (1,2), integral one. The compact part
misses the support; the finite measure term is $O(T^{-1})$. Its Fourier
transform converges to the indicator of $b$, with Schwartz domination.
Therefore each atom agrees and discreteness gives equality everywhere.
Then read local atoms, continuous terms and normalization separately.
Do not assume the second measure is pure point; establish its spectral
location and discreteness first. If a remainder contains infinite constant
density, the same long test need not kill it.


<a id="mechanism-14"></a>
## 14. Encode and decode all labels in one controlled spectral probe

[Paper IV, `profile:phase`, `profile:eigenvalue`, `thm:profile`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex).
Construct an actual compactly supported nonnegative multiplier with
nowhere-zero Fourier transform $L(t)$ whose phase is strictly monotone
in a narrow arc. The source truncates a gamma integral, bounding the
error in phase derivative by the same decaying scale as the genuine
derivative (uniform small absolute error alone would not suffice).
Use disjoint argument sectors for conjugation signs, coded amplitudes
for distinct type orbits, and angle for frequency. Choose amplitudes
from actual summability/trace-norm bounds before reading the frequencies;
a dominating trivial term ensures a nonnegative profile. The joint
eigenvalue $a_\rho i^{s_\rho}L(t)$ can now be inverted in order: sector,
angle, radius quotient. A single class on complete powers yields exact
cyclic moments; poles and residues of their generating function recover
individual eigenvalues and multiplicities. This solves a joint identity
rather than separate marginal spectra. Check that the same supported
operator realizes the code and all moments, not a formal labeled sum.
Exact countably infinite recovery does not give a stable inversion from
finitely many approximate moments or a polynomial-time computation.


<a id="mechanism-17"></a>
## 17. Reveal an invisible defect at a calibrated root and cancel with different precision levels

[Paper V, `reductions:adjoint`, `powers:repeated`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex).
Traces of powers miss nilpotent Jordan parts. The source passes to an
endomorphism quotient (dual to the monodromy centralizer) and uses
projections onto strings to prove a nontrivial Jordan block must remain
at the KNOWN root 1. Twist to a calibrated root $\lambda$. Polynomial
functional calculus isolates the analogue of
$(\lambda I+J)^m-\lambda^mI=m\lambda^{m-1}J$ for $J^2=0$.
Instead of dividing away a growing precision loss, round two coefficients
at different depths, retain the exact difference as a correction, and
prove the combined two long rows plus shorter correction equal the
original detecting polynomial modulo the annihilator. Bound each actual
coefficient and denominator; evaluate on the SAME period matrix and
input vector. The source then contradicts an independent bound on leaked
information. Reuse when a numerical trace is blind to an algebraic defect:
construct an auxiliary representation where the defect survives and its
location is known; use exact cancellation before any rounding, then pay
precision and the correction; detect through a different observable.
No identity may be applied to two separately sampled input vectors.


<a id="mechanism-21"></a>
## 21. Use a long auxiliary nilpotent string to recover an invisible full object

[ATC VI, `finite:string`, `finite:nodal`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex), lines 43366-43523.

Let N be nilpotent, and S_l a chain with basis e_0,...,e_(l-1), N e_j=e_(j+1). In the tensor product the kernel of N⊗1+1⊗N consists exactly of vectors sum_j (-N)^j v⊗e_(l-1-j) with N^l v=0. The quotient identifies v⊗e_j with (-N)^j v⊗e_0. Thus if l is at least the nilpotence index, kernel and cokernel recover the ENTIRE original vector space, equivariantly with known extreme weight twists. Recover the full Weil trace from the restricted trace by the explicit scalar geometric sum. Crucial: the paper constructs the required string on the same marked arithmetic (symmetric power of a marked elliptic curve with a weight-correcting line); the abstract probe alone does not transfer. The full trace still cannot distinguish arbitrary Jordan blocks; separately pay the source's Frobenius semisimplicity hypothesis. Reuse any time a boundary observable loses interior modes: prove a finite-dimensional exact embedding/extraction and realize the probe in the actual admissible category.


<a id="mechanism-22"></a>
## 22. Separate growth strata with one joint orthogonality limit

[ATC VI, `realization:growth`, `thm:realization`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex). If a finite sum of differently weighted compact characters vanishes on a density-one prime set, divide by its largest power of p. Bounded lower-weight terms disappear; the common prime mean-square law for the remaining compact simple characters yields the sum of squared absolute coefficients. Therefore the leading combination vanishes identically. Remove it and repeat. Apply this to an interpolated numerical trace sum AFTER recovering genuine geometric representations and returning them to the original compact object. Orthogonality identifies the coefficients with actual nonnegative integer multiplicities of the target character, not merely rational or real weights. Even/odd weight is handled by twisting with known geometric lines or a weight-one representation and taking a simple summand; induction then restriction recovers arbitrary field inputs. Verify density-one errors vanish in the same weighted windows, finite number of strata, and genuine simple character orthogonality; generic averaged trace equality alone does not certify positivity.


<a id="mechanism-34"></a>
## 34. Restore nonnegative coefficients before extending convergence through a signed quotient

[ATC VII, `thm:first`, `first:remainder`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex), lines 1750-2000.

A semisimple candidate decomposes by real time exponents as sum_a exp(ax) U_a. Compare first traces with a cuspidal self-pair, whose logarithmic coefficients are nonnegative |c_vj|²/j. Landau's positivity theorem makes its series converge for Re s>1 from continuation and absence of larger real poles. At hypothetical largest b>0 divide first traces by q^b: the dominant compact character becomes square-summable with weight 1/q by convergence at 1+2b and bounded lower weights. But the common representation-pair orthogonality identity has positive logarithmic divergence equal to sum of squared multiplicities, impossible. All a≤0; determinant product of modulus one forces all a=0. The same log main term, bounded by the simple pole of the actual self-pair, forces End dimension one, hence irreducibility.

To extend the residual beyond first measured powers, write the ratio of partial self-pairs as P_c/P_d, where P_e=exp(sum over unmeasured powers |e_vj|² q_v^-js/j). The signed log coefficients cannot use Landau directly. The now bounded spectral trace provides P_d absolutely convergent for Re s>1/2; multiply back P_d, cancel the common poles at one, and use independent zero-free curve self-pair to get holomorphic P_c there. Apply Landau to its NONNEGATIVE coefficients, then recover convergence of the log. This is a general signed-quotient trick: restore a paid positive comparison, not termwise cancellation of absolute values. If the denominator can vanish or common poles do not cancel, the extension is invalid.


<a id="mechanism-35"></a>
## 35. Bound all integer residues simultaneously, then separate atomic and continuous measures

[ATC VII, `divisor:few`, `divisor:time`, `thm:grouped`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex), lines 2051-2325.

The positive remainder gives weighted residual mean square O(1/delta) as s→1/2+. The quotient's logarithmic derivative has integer residues b_t on the critical line. Test any finite trigonometric polynomial D(y)=sum a_t e^-ity against it; weighted Cauchy–Schwarz gives |sum a_t b_t|²≤C sum |a_t|² by prime-phase orthogonality. Terms with residue degree times power≥3 vanish in the normalized limit; degree-two and square terms are grouped at the SAME time 2 log p. Fix each finite frequency set before delta→0, so no separation constant enters. Choose a_t=conjugate(b_t); every finite energy sum≤C. Integrality gives globally finitely many nonzero residues.

Hadamard factorization then expresses the completed quotient as an exponential of an affine function times a finite signed divisor product. Differentiate log twice, killing affine terms and supplying factor x to the Laplace transform to make the gamma kernel integrable at zero. Uniqueness of Fourier transforms of finite exponentially tilted measures makes atomic prime masses and continuous gamma/zero densities separate. Each prime grouped atom is zero. Divide continuous identity by exp(x/2); the strict gamma real-part bound leaves a decaying term, while a finite trigonometric polynomial has limiting mean square sum |b_t|². This kills every residue, then every gamma discrepancy by Vandermonde. Functional equation pins the leftover positive conductor factor. Reuse to force exact identity from a uniform energy estimate plus discrete defects, and only then apply distributional separation. Without integrality, a summable infinite family may remain.


<a id="mechanism-36"></a>
## 36. Resolve coincident frequencies with independent phase labels; reset one local charge

[ATC VII, `individual:dense`, `thm:local-factors`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex), lines 2326-2455.

When rational-prime time k log p merges distinct places, global coefficient equality gives only sum_{f_v|k} f_v D_(v,k/f_v)=0. Apply the SAME completed comparison to all unitary Hecke twists; local restrictions are dense by duality of the injected local ideles, and finite-unit restrictions can be prescribed exactly by compactness. For phases y_v of unramified twists the equation becomes a Laurent polynomial sum f_v D_(v,k/f_v) y_v^(k/f_v)=0 on dense torus. Its monomials are distinct, so each coefficient vanishes. Newton identities recover all local polynomials, not just grouped ones. Degree saturation then forces no higher monodromy strings and full inertia invariants at spherical places. To recover local conductor, use one sufficiently ramified twist at v, unramified everywhere else: both local conductors reset to the known nm, the others do not change. Compare original and twisted global weighted sums and subtract; isolates the actual v-defect. Essential: legal independent labels or a dense family, and exact locality of reset. A hypothetical freely selected phase on a constrained torus does not separate contributions.


<a id="mechanism-37"></a>
## 37. Detect a bad local block by constructing a smaller-rank dual test and an uncancelable pole

[ATC VII, `tempered:half`, `tempered:glob`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex), lines 2970-3158.

A nonzero real shift a implies opposite blocks St_m(rho) with total rank 2md≤n. Thus the dual supercuspidal rho^vee has d≤n/2. Construct a global test sigma of that rank with prescribed v-component: at v use genuine matrix coefficient of rho^vee compact modulo center, at other finite places spherical test, at infinity shrink compact support until only the identity contributes to the Poincare series at one. Cuspidality follows by unfolding: the zero local Jacquet module expresses every vector as differences whose Haar integrals cancel. Select an actual nonzero cuspidal summand and pair away factors with a linear functional to obtain the prescribed local simple. Its curve realization is already paid in smaller rank. The partial Rankin–Selberg product matches V⊗W by good local parameters; its spectral divisor and reciprocal deleted factors ensure nonzero finite value at the forbidden local pole s0 (strict location checked using a≤1/4). Restoring factors cannot cancel because all are zero-free. Full product must be entire for distinct ranks, contradiction. This is rank descent by a constructed detecting dual test, not circular induction on the full statement. Reuse when a bad object contains a component with an identifiable forbidden pole or invariant and a smaller-rank test can be globalized with prescribed labels. No polynomial guidance follows absent cost accounting.


<a id="mechanism-39"></a>
## 39. Count hidden blocks by shifted dual poles; subtract unwanted sheets before induction

[ATC VIII, `thm:blocks`, `thm:artin-tests`, proofs](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.tex), lines 836-945, 1230-1320.

Globalize a local supercuspidal A (37). The corresponding curve WD self-pair pole counts End dimension one, so its parameter is one string U[b]. If b≥2, tensoring with dual contains a length-three string with trivial Weil multiplicity, generating a forbidden pole at -1. Hence b=1. Testing pairs at zero gives exact Hom dimensions; it proves choice-independence and injectivity of the construction. For arbitrary tempered block list A_i[b_i], test with a globalization of A^vee at s=-(b-1)/2. The real part selects b and the pole order counts the multiplicity of A[b]. Identified blocks consume the entire dimension; no unclassified summands remain. This still does NOT identify the conventional labels: the paper exhibits an involution twisting even-dimensional irreducibles by an unramified quadratic character that preserves the entire pair-factor table! Need independent local epsilon/Artin tests. To realize every finite-image Weil simple, choose a global field whose completion realizes it, then restrict regular representation of common Galois group: regular module restricted to decomposition group is a sum of regular modules, containing the simple. For general irreducible unitary Weil modules an unramified twist makes Frobenius power act trivially after centralizing finite inertia; now finite-image surjectivity suffices.

When a field cover has extra local sheets, do NOT subtract equal-dimensional trivial representations after induction (wrong nontrivial characters remain). Take virtual difference chi-1 on the inducing field, prescribing chi=1 at all unwanted local sheets, then induce. Mackey restriction is sum over local completions; unwanted sheets vanish individually. Deligne's integral dimension-zero Brauer induction generates all needed local virtual differences, so finite solvable tests can detect local parameters without unproved general converse. Verify permissible induction and local character prescription. This combines exact local detection, dimension saturation, explicit counterexample to insufficient labels, and repair.


<a id="mechanism-40"></a>
## 40. Force a nonzero component by constructing two norm readings with unequal scales

[ATC VIII, `thm:slices`, `thm:short`, `exhaustion:estimate`, `trial:pole`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.tex), lines 3988-4235.

Analytic hypotheses give an isometry on the determinant slice after projecting off the desired cuspidal subspace. Need an explicit common test with rows large and columns negligible. For any nonzero Whittaker tensor choose a compact positive-measure neighborhood where a distinguished row coefficient has modulus≥c. Let x=-log R/2; tests phi_(k,y)(z)=phi(z-y)Psi_R(kz) use 0<|k|<R, with smooth infinite cutoff scaled by R and integral finite lattice. Uniform translated derivative bounds make Fourier column norm O_M(R^-M) for every M. For the row norm average over translations y and triangular integer weights p_R(k)=(R-|k|)_+/R² (difference of two independent uniforms). The same coefficients c_g(u) appear after dilation because unitary central character cancels. Reinsert k=0: each h term is sum_u |R^-1 sum_j c_g(u+jh)|²≥0. Keep h=0, subtract the paid k=0 correction, bounded by D_phi(0)/R times O(e^-x)=O(sqrt R) contributing translates of a fixed lattice. Positive remaining coefficient ≥D_phi(0)/2; distinguished row gives norm²≥c' R^-d-1/2 on one test, while same test has rapidly decreasing column. Divide: distance of normalized row from target projection≤sqrt(column²/row²)→0. The zero subspace has distance one, so target is nonzero. If lower-rank twists give no poles this produces a rank-n pole; on the common curve Hom/irreducibility identifies the unique actual constituent. Reuse when direct construction of a desired subspace is hard but two exact readings coincide on its orthogonal complement: produce a common input via a positive autocorrelation average with explicit subtraction and asymmetry of exponents. The uniform column estimate and slice isometry are real obligations.


<a id="mechanism-48"></a>
## 48. Force a spectral witness into a forbidden open gap using a calibrated tensor product

[GLN, GaussianModel/ArthurParameters/Ramified/HeckeBound.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/ArthurParameters/Ramified/HeckeBound.lean), `bounded_of_connected`, `exists_bounded`, `exists_coefficient`, `heckeBound`; related TraceBound/Main.lean `arthur`.

A common spectral-gap theorem forbids a coupled reading y in certain intervals. Under the full-word condition, choose an actual tuning witness with interval (s,t) of achievable coupled values and known s lower bound. If b exceeds the proposed bound, its product with s is large enough for the gap theorem. On the tensor-square product, find forbidden value y strictly between (b s)^2 and (b t)^2. Then sqrt(y)/b belongs to the tuning interval. Coupling multiplication transports the original b and tuned sqrt(y)/b to sqrt(y), and tensor square yields exactly y in the forbidden interval, contradiction. This requires the source's gap theorem and actual interval of achievable tunings, not merely dense approximate spectra. Full-word failure handled by bounded word length; disconnected root systems factor into proper components by strong induction on rank with additive exponents, using exact product of Hecke operators and preserved reached subspace. To bound a coefficient, use finite word-length induction: triangular relation with all lower terms, choose maximum constant over finite lower words; norm bound for normalized KL operator transfers to actual matrix coefficient by Cauchy–Schwarz and residue normalization. Reuse for spectral upper bounds where scaling directly cannot preserve admissibility: tune via legal auxiliary family and test a joint product against a strictly forbidden interval. Do not confuse this uniform existence of constants with an algorithm unless constructing the tuner and finding the gap consume polynomial resources.

<a id="mechanism-55"></a>
## 55. Separate immutable counting geometry from signed coefficient windows; reconstruct labels from three moments

[ATC XX, `records:moment`, `windows:graph`, `windows:theorem`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XX/paper.tex), lines 6819-6890,7221-7445.

For an unweighted geometric count with a reserved component, source has positive pairs u_h+v_h=X+1; free digit u_h-1 encodes an index, tag and multiplicity with unique point for fixed digits. For |z|≤X^C, use C+2 base-X digits of z+X^C. A digit restricted to 0,…,|a|-1 represents the exact integer multiplicity, with positive and negative windows distinct. Conditions stay semialgebraic after polynomial substitution. Subdivide no main component and count no point twice in the whole geometry; additional padding pairs have separately priced exponent cost, preserving the unweighted pole data. Approximate array entries at accuracy A+b ell+1 for a box of O(X^(b ell)) terms, and pay uniform tails to recover full signed sum. Boundary germs need their own exact prescription; ordinary limits can give wrong values. In source torus example, rational dilation forces zero second difference in log-scale, inversion forces two affine defect laws related by exponential scaling; only both zero satisfy this over unbounded scale.

For distinct linearly independent complex rows v_i with weights w_i>0, quotient affine-coordinate functions by nullspace of moment Gram matrix through degree 2. Full row rank makes it all functions on rows. Third moments define operators D_p by <f,D_pg>=sum_i w_i conjugate(f(v_i)) v_ip g(v_i), exactly coordinate multiplication on same space. Commuting joint eigenlines recover whole row tuples and squared norm of projection of constant 1 gives weights. This avoids cross-matching separate marginals. For bounded rows, integer total weight and a rational separation Gram constraint, compact semialgebraic candidate tables plus arbitrary-precision moment enclosures allow certified isolating labeled boxes via real algebraic decision procedure; compactness and uniqueness ensure termination, NOT a polynomial runtime bound. Reuse when geometry must carry exact query labels without changing a global count, or joint low-order moments need reconstruction. Row independence, legal coding/window tests, multiplicity budget, and explicit tail/separation bounds must hold in receiving problem.

<a id="mechanism-61"></a>
## 61. Avoid a bad comparison prime by constructing a companion with the identical local parameter

[GLN, Results/Clauses/GaloisRepresentations/WeightMonodromy/ArithmeticRepresentations.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/GaloisRepresentations/WeightMonodromy/ArithmeticRepresentations.lean), `isIntegral_of_span`, `roots_eq`, `companion`, `arithmetic`; related Results/AllFields/Purity/ArithmeticCriterion.lean.

A weight decomposition spanning the whole vector space forces all characteristic roots integral, since a nonintegral root has nonzero generalized eigenspace independent of all integral-root weight spaces. For v at the chosen coefficient prime this direct away-prime argument cannot be used. First realize one common isobaric automorphic parameter A carrying the actual representation. Choose another coefficient prime l' away from v and its geometric companion through A. Construct the common arithmetic datum for the companion with the SAME field and polynomials, transporting the coefficient embedding by sigma'^{-1}sigma and taking a finite union of exceptional places. Equality of full local WD parameter gives all power traces equal, hence monic characteristic roots equal by Newton/power-sum uniqueness. Prove integrality at l' by the away-prime theorem; transport integrality back through field isomorphism. Then match the two definitions of weight spaces using every algebraic conjugate, and use conjugacy invariance to cover all charts. This is a useful avoiding-bad-prime mechanism: don't change the quantity itself, construct a legal companion with EXACT full invariants, then apply the theorem where its hypotheses are satisfied. A standard Euler factor alone can omit monodromy/inertia modes; the source uses full parameter to prove roots_eq.

Related purity route: multiply a trace identity by actual Tate scalar to make a representation an integral summand, adjoin complementary constituent matrices by direct sum, apply integral piece theorem, untwist to recover geometricity of each constituent. Semisimplify preserving every trace and use Brauer–Nesbitt with semisimplicity to transport geometricity. Trace-summand equality does not itself force an arbitrary nonsplit representation geometric.

<a id="mechanism-78"></a>

## 78. Turn finite averaged distance into an exact scaling law

**Source:** GLN, Motives/AbelianVarieties/Shtukas/Scaling/ExactLawDepthZero.lean, Marked.affine, HasStages.theoremC.

**Construction and closing step:** First cap the flags and choose finite support A of the weight; for every sufficiently large M use the same staged marking law to bound the integral of the nonnegative comparison distance by a quantity tending to zero. Change variables to the finite colored quotient. Mean zero and nonnegativity force each color distance zero, hence equality of the reduced horizontal flags at s and ps with Frobenius shift. For arbitrary flags clip to [−b,b], normalize the cap by affine scaling, use the exact affine shift law (weight mass 1), then pass to the two limits using flag tightness and finite image of the support.

**Transfer gate, cost and test:** The scalar integral→pointwise step is valid on the finite faithfully weighted colors, not arbitrary null points. Verify all local constancy/support and uniform clipping approximations; positivity alone is not enough for signed integrands. On a finite uniform set mean nonnegative distance≤1/M for every M forces every distance zero; if one color has zero mass, no inference there.

<a id="mechanism-80"></a>

## 80. Separate a hidden induced character by differential coset tests

**Source:** GLN, Results/AllFields/LanglandsGroupUniqueness/InducedCharacterSeparation.lean, Lin.induce, Lin.eq_of_induce, Lin.separate.

**Construction and closing step:** Extend a one-dimensional subgroup character by zero. On coset representatives construct the induced monomial matrix, with one supported entry per row/column. Evaluate the induced character at ag for all a in a normal subgroup N of H. This is a linear combination of actual characters θ_t of N, with coefficient e(y_t⁻¹gy_t). Linear independence of distinct monoid homomorphisms identifies the coefficient at the identity coset whenever every off-coset restriction differs from that character for both candidates. Use nonzero character on H to rule out a missing matching label. Twisted tests and a finite intersection of open normal kernels establish separation in Lin.separate.

**Transfer gate, cost and test:** Need normal N, exact jointly translated tests, and label separation, not just equality at g. For C₂ characters 1 and (−1)^a, two equations at a=0,1 recover two coefficients; identical characters leave only their sum.

<a id="mechanism-82"></a>

## 82. Construct the composite representation and use power-sum recovery at matched places

**Source:** GLN, Results/Clauses/AutomorphicForms/CuspFormCorrespondence/FunctorialLifts.lean, roots_frobenius, s_lifts.

**Construction and closing step:** In one datum D choose all attached parameters ρ_i; dimension match uses equality of local root multisets and known rank. Assemble joint compact map Φ from them, compose the actual representation r∘Φ, and obtain attached global candidate Y′. Induct on powers of the same Frobenius to prove trace(ρ(Frob)^m)=Σ λ^m; power-sum injectivity yields equality of root multisets. At the intersection of all cofinite good places, compare Y and Y′ against the same joint Φ(g). Strong multiplicity one identifies them globally; existing local comparison of the reconstructed Y′ supplies the all-place conclusions.

**Transfer gate, cost and test:** Requires actual group homomorphism/model, same Frobenius labels, known finite ranks, and multiplicity-one theorem. Arbitrary independent local multiset choices do not define a global representation. For λ={2,3}, traces t₁=5,t₂=13 give product (25−13)/2=6 and roots of x²−5x+6. Without t₂, {1,4} also has trace 5.

<a id="mechanism-84"></a>

## 84. Show each summand trace zero by uniform support-shift nilpotence

**Source:** GLN, Results/AllFields/ProperMotives/TraceVanishing.lean, Free.trace_sum, nilpotent, split.

**Construction and closing step:** Build the finite support filtration W_s=γ⁻ˢ(V) ending at ∅. Functoriality of pullback makes the s-th iterate factor through relative cohomology of W_s; at ∅ this is zero. Split disjoint components by actual localization exact sequences, making the projections natural in coefficients. If the action is a finite sum of compatible operators N_a on all finite levels and N_a^r=0 with one r, each inverse-limit operator is nilpotent by coordinatewise iteration; after scalar extension trace of each is zero. Add traces, not nilpotency of their sum.

**Transfer gate, cost and test:** Need common exponent r and coefficient-compatible maps; arbitrary nilpotent sums need not be nilpotent. E12 and E21 on a 2D vector space each square to zero; sum squares to identity but trace is still zero. If nilpotence indices grow with the levels, the inverse-limit argument fails.

<a id="mechanism-100"></a>

## 100. Exclude an entire finite-image summand by a fixed-vector spectral contradiction

**Source:** GLN, Results/Clauses/AbelianVarieties/WeightOne/RationalModel.lean, pow_eq_one_of_finite, root_of_fixed, finite_part, model; Generation.lean, occurs, generation.

**Construction and closing step:** Choose a real good Frobenius where the given spectral hypothesis excludes roots of unity. A finite-image subrepresentation forces a positive power of that Frobenius to be identity by pigeonhole and cancellation in the group. If it contains nonzero x then (I−A^j)x=0, so det(I−A^j)=0 and spectral mapping gives a root z of A with z^j=1. Contradiction eliminates the entire finite summand. The complementary semisimple factor now fills the whole representation and embeds in the geometric model. For a coefficient field, assemble all embeddings into one block sum before descending to Q_l; transfer trace bounds and root exclusion through the full characteristic polynomial, then recover the labeled constituents by exact polynomial product and nonzero scalar normalization.

**Transfer gate, cost and test:** Need one place where every allowed root is non-root-of-unity, actual finite-image hypothesis, and semisimple decomposition; a bound on the modulus at one root cannot exclude all finite factors. A matrix diag(2,3) has no root of unity and no fixed vector for any positive power; diag(2,1) is a counterexample to inferring from only one large root.

# Global bounds, contradiction and amortized gains

Read the [decision guide](proof-closure-mechanisms.md) first. These are source-traced mechanisms; apply their stated hypotheses and charge all costs in the receiving theorem. IDs are stable across the collection.

<a id="mechanism-1"></a>
## 1. Fix the supply before amplification

[Paper I, the proof of Theorem 2.2, label `price:height`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex).
Choose one sufficiently large common witness decomposition $T^k=D+E$,
reserve a strictly positive fraction of the saving, then repeat that fixed
alphabet. Partition expansion words by whether they contain at least
$\rho j$ copies of $D$. A retained word saves on price; a discarded word has
many error factors and gains precision. Pay the total number of words and
all coefficient/denominator growth, not just a typical word. This avoids
requiring bounds on the denominators of infinitely many separately chosen
approximants. In the source the per-factor price margin is
$\rho k\delta-2w\log 2>0$; the precision still exceeds height after the
complementary loss. Spatial dilation protects one common trace contribution.

For a new application, exhibit the repeated operation and a fixed alphabet,
prove the two word bounds on the same expansion, and give the strict net
margin. If the task is finite constructive, count the implicit word sum's
actual evaluation cost; the existence argument does not enumerate it in
polynomial time. Failure test: when the retained-word saving does not pay
for the logarithm of the word count, repetition gives no strict saving.


<a id="mechanism-2"></a>
## 2. Amplify one shared component against independent residuals

[Paper I, `thm:energy`, sections `sec:energy` and `sec:fourier-cost`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex).
Start with a disputed nonnegative quadratic charge on a fixed common component.
Construct two lawful superpositions using separately chosen translates. In
three progressions indexed by $-n,\ldots,n$, the number of zero-sum triples
is exactly $3n(n+1)+1$. The two superpositions have that many common
untranslated convolution terms. Quadratic scaling makes their discrepancy
order $n^4$, while a proved input energy bound and diagonal restriction give
order $n^3$. Control the mixed remainder by actual mean-square decay and
phase cancellation before dividing. This closes the missing equality instead
of giving a more elaborate representation of its residual.

Transfer test: if one has proved $r(3n(n+1)+1)^2\le Cn^3+o(n^4)$ for a
fixed $r\ge0$, division by $n^4$ forces $r=0$. Neither the order gap nor
independence may be assumed. Two unrelated copies of a bad object do not
produce the shared signal required by the argument.


<a id="mechanism-3"></a>
## 3. Propagate zero discrepancy from sparse to arbitrary directions

[Paper I, `integer:scalar`, `integer:probe`, `integer:triangle`, `integer:uniform`, `integer:integrate`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex).
The source proves a determinant volume identity in all finite dimensions.
Write the unknown actual volume $V(B)$ and the predicted polynomial $D(B)$.
The Schur complement gives the exact identity for an added wide probe,
$D(B[x,T])=TD(B)-\partial_{xx^t}D(B)$. Actual projection and width bounds,
paired with the limiting loss, make $\Psi=V-D\ge0$, vanishing at a split
matrix and tending to zero as one width tends to infinity.

The decisive difference is not a new estimate on $V$ alone. For
$g=-\Delta_i\Psi\ge0$ along a positive definite rank-one segment $B(r)$,
subtract the **exact candidate** relation from the actual inequality, then
pass to the wide probe limit. The source obtains
$$
g'(r)\le t g(r)+s\Psi(B(r)_{-i}[x_{-i},t]).
$$
The last term still has the current size. Eliminate it constructively:

1. Start with one off-diagonal pair. Subtract a two-supported rank-one
   matrix to isolate a variable, then travel back from the split matrix.
   Deleting a coordinate of the support splits the forced term into
   smaller blocks. Choose one large enough probe width for the segment.
2. Propagate along all two-supported directions, using the same split
   of the forced term and smaller-size induction.
3. Put one diagonal $u$ sufficiently high. For $0<\delta<\lambda_{min}(A)$,
   write a block matrix with column $b$ as a split matrix with blocks
   $A-\delta I$ and $u-\|b\|^2/\delta$, plus the rank-one additions with
   vectors $\sqrt\delta e_j+(b_j/\sqrt\delta)e_n$. Each is two-supported.
   This proves equality uniformly for sufficiently wide last variable.
4. Use that wide-variable result for the forcing term on an arbitrary
   compact positive-definite segment. Now Gronwall gives $g=0$ from
   $g(0)=0$. Take the width step to infinity to recover $\Psi=0$.
   Spectral decomposition reaches every positive definite input from a
   small scalar matrix; continuity pays the semidefinite boundary.

The source establishes the directional integral law separately by finite
random increments of the correct mean velocity, a stopping estimate, and
backward traversal with a small shifted diagonal. The number of steps can
be chosen after the auxiliary scale. It does not assume differentiability
of the limiting loss. For a new proof, find an actual error law, split
base, sparse directions, and a buffer whose wide regime kills the
same-size force. Prove these three constructions rather than asserting
that induction from special cases covers the general case.

Failure test: a nonzero same-size force cannot be erased; on a finite
interval $g'\le Cg+\epsilon$, $g(0)=0$ implies only
$g(r)\le\epsilon(e^{Cr}-1)/C$ for $C>0$. Uniform error control is needed
before the limit. This is not a polynomial algorithm without a finite
construction and full selection/evaluation bound.


<a id="mechanism-4"></a>
## 4. Integer values from nonnegative finite-rank coefficients

[Paper I, `thm:integer` and `integer:scalar`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex).
After establishing $V(B)$ as the coefficient of $v_1\cdots v_r$ in
$\det(I+\operatorname{diag}(v)B)^k$, take the all-ones matrix. The resulting
actual nonnegative rank volume is $k(k-1)\cdots(k-r+1)$. For any noninteger
$k>0$, $r=\lfloor k\rfloor+2$ gives exactly one negative factor. Thus
integrality is forced by positivity in every finite size. For $k=2.4$ the
first three tests do not detect failure, the fourth does. The construction
must supply the actual rank and all sizes (or a proved finite upper bound
on the required size); one cannot postulate positivity of a formal power.


<a id="mechanism-7"></a>
## 7. Amplify small group errors without paying the amplified endpoint

[Paper II, `estimate:phases`, `thm:estimate`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex).
For a nonzero compact torus discrepancy, some integer multiple lies outside
a fixed neighborhood of zero (the first multiple reaching 1/4 of a unit
circle has not passed 1/2 when the initial phase is smaller). Compactness
provides a finite bank of detecting tests with one positive separation.
Choose a power separately for each bad place. Compare two bounded starting
objects through a common endpoint at that power. Its individual cost can
be enormous; only the two start costs need a uniform bound when the two
independent transport estimates to the endpoint are uniform in the power.
The source uses the exact triangle to bound the number of exceptional
places $r$ in each unit shell:
$$
\epsilon\le C(\lambda+\lambda^{-1}r^{-1/16})
       +3c_Y(3\lambda/8)+32Cd/(\lambda n).
$$
Choose small $\lambda$ first, then large $n$, bounding $r$ independently of
$n$ and of the individual powers. This gains an actual summable error, not
only pointwise approximate correspondence. If costs in either route grow
with the selected power or comparison endpoints differ, the argument fails.


<a id="mechanism-11"></a>
## 11. Annihilate a finite persistent obstruction bank by legal polynomial changes

[Paper III, `recognition:boundary`, `recognition:coefficients`, `recognition:eliminate`, final proof of `recognition:criterion`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/III/paper.tex).
A hidden kernel produces a nonzero marked character. An iteration that
strictly increases a discrete denominator exponent while retaining its
uniform upper bound forces a boundary pole. This gives an independent
constant $D(q,M)$ such that at least one of the first $D$ boundary
coefficients is nonzero after **every** allowed field change, because
$q$, the cut, the order bound and the detecting class are preserved.

Construct a family of actual transformations rather than fitting values
of a surrogate: the additive polynomials $P(V)=\sum_{j=0}^m a_j V^{p^j}$
produce separable changes at the fixed cut once $a_0\ne0$ and the leading
coefficient is one. Compute how the first $D$ coefficients transform:
Frobenius is linear over $\mathbb F_p$, and the actual new coefficients
$H_d(a)$ are homogeneous quadratics. Let $m=2D$ and initially permit all
coefficients. There are $Df$ homogeneous quadratic equations in
$(2D+1)f$ variables over $\mathbb F_p$, where $f=[\mathbb F_q:\mathbb F_p]$.
The degree sum is strictly less than the variable count. Chevalley--Warning
makes the number of solutions divisible by $p$; the zero solution implies
a nonzero one. Now prove the repairs: trim leading zeros, strip common
Frobenius powers (each $H_d$ transforms compatibly), and rescale the
variable to make the leading coefficient one (each transformed equation
is multiplied by a nonzero scalar). The final change is legal and kills
all $D$ coefficients, while the independent persistent-witness result
requires a nonzero one. This closes the contradiction.

The reusable move is **uniform persistence + simultaneous annihilation +
nondegenerate repair**. Prove a fixed bound on the index of some surviving
witness under all legal transformations. Then design an overparameterized
homogeneous polynomial action on those actual witnesses; establish the
counting theorem's degree condition and recover admissibility after
solving. Do not bound the witness index by a quantity that grows with the
transform picked to annihilate it. Do not impose nonhomogeneous monic or
invertibility constraints before the counting step without separately
proving existence; the zero solution must exist and the nonzero repair
must preserve all equations. Finite-field existence is not in itself a
polynomial algorithm for finding a witness. This mechanism may apply to
non-algorithmic arithmetic existence or contradiction problems without
using an ATG cost theorem.

<a id="mechanism-12"></a>
## 12. Make a persistent residual create separated states in a compact space

[Paper IV, `thm:exhaustion`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex).
A supposed positive degree residual is forced by a strict auxiliary profile
inequality to persist under every positive translation on one fixed tape.
Widely spaced translations of a common positive-rank test give cuts that
pairwise sum to the whole tape, hence have fixed positive separation in
rank distance. Take a cluster point of the actual rank evaluations. Its
cut becomes a fixed coherent comparison, so the distance to that cut is
a continuous expression in the evaluation. Two translated cuts must be
closer than half their fixed separation to the cluster cut, contradiction.
This proves no residual, not just a compactness statement. Reuse when a
bad witness can be propagated into arbitrarily many separated instances:
construct them on a common object, prove the separation, and pay the
bridge from available compactness to the required metric. Weak compactness
alone cannot rule out an infinite orthonormal sequence with norm distance
$\sqrt2$; the continuity of the actual distance is a decisive hypothesis.


<a id="mechanism-13"></a>
## 13. Threshold a cumulative estimate to force a strict exponent gap

[Paper IV, `diffusion:threshold`, `diffusion:vanishing`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex).
A nonzero derivative can average to zero. The source biases one profile
with the derivative of the other; the exact triangular overlap derivative
then contains $-2\epsilon\int(A\phi)^2<0$. It bounds the cumulative prefix
$H_z(s)$ between $s(m(z)-Lb^2)$ and $sm(z)$, with no approximation to its
derivatives. A threshold maximizing $H_z(s)-q s$ has distinctly different
outcomes on the two sides of a margin $2Lb^2$. Choose displacement
$v=b^{3/2}$, between $b^2$ and $b$. There is a set of thresholds of size
order $v$ with change at least $b/2$, so squared response has lower bound
order $vb^2$. The independent diffusion energy budget bounds it by
order $v^2b$. Since $b/v\to\infty$, the hypothetical derivative cannot
be present. This is a proof recipe for extracting evidence from small
changes without estimating a derivative of noisy data: bias the test so
the derivative has a strict squared sign; threshold cumulative bounds;
choose an intermediate scale with explicit two-sided margin; integrate
only the reliably switched thresholds and contradict an independent cost.
At $v\asymp b^2$ the signal may be hidden by error, and at $v\asymp b$
there is no asymptotic cost gap. Both scales matter.


<a id="mechanism-16"></a>
## 16. Transform a recurrence violation into repeated strict gain of a bounded objective

[Paper V, `thm:moment` (proof), `thm:radius`, `thm:good`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex).
A recurrence for a sequence of matrix powers gives a recurrence for
products by taking the tensor square of its companion matrix, without
assuming simple roots. Test a hypothetical incorrect extremal growth
rate against that exact recurrence. The source arranges almost-invariant
side transformations of one optimal center; composing them with the
fixed recurrence coefficients would read a second independent variable.
This forces a positive information gain. Perturb the parameter, delete
one group and return to the same zero-parameter objective on the shorter
list. The gain is at least $tc_*/2-t^2-o(1)$ for a fixed $c_*>0$. Freeze
$t=c_*/4$ and $N>16/c_*^2$ BEFORE taking the limit. Summing $N$ gains
contradicts the proved common budget $[0,1]$. This is an amortized
contradiction from constructed gain, not an assumption of progress.
Show that the same feasible flags survive the deletion and reparameterization.
If the per-step gain decays with the chosen number of groups, a telescoping
sum need not exceed the budget. For purity, a separate determinant equality
then forces all individual upper-bounded roots to attain the bound; a
mean determinant constraint alone cannot do this.


<a id="mechanism-19"></a>
## 19. Transfer a multiplicative integrality budget through a determinant

[GLN, PCurvature/Units/Eigenvalues/Main.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/PCurvature/Units/Eigenvalues/Main.lean), `div_mem`, `relative_mem`, `det_mem`, `ratio_mem`.

For equal-cardinality multisets S,T of nonzero elements of a commutative field, suppose a/b lies in a multiplicatively closed submonoid M for every a in S,b in T, and product(T)/product(S) lies in M. To force a/b for a,b in S, remove b from S and c from T, pair the remaining lists, and multiply a/c, the determinant ratio, and the remaining matched ratios. The product is exactly a/b. No inverse closure of M is needed. In GLN the horizontal Frobenius identity gives the cross ratios as eigenvalues of a tensor with an inverse transpose; a maximal normalized eigenvector coordinate and geometric-series integrality prove membership; the inverse determinant series supplies the balancing ratio. This is an exact cancellation of a potentially large multiplicative ledger. Check nonzero denominators and equal cardinality; a one-direction bound alone does not suffice. For additive valuations this produces a uniform difference bound only if the actual sum budget is paid.


<a id="mechanism-23"></a>
## 23. Convert nonalgebraicity to excess simultaneous jets and contradict a zero estimate

[GLN, PCurvature/Monodromy/Main.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/PCurvature/Monodromy/Main.lean), `algebraic_map`; also PCurvature/Hull/Main.lean and PCurvature/Units/ScalarEquation/Main.lean.

Work on one versal parameter space for a flat irreducible tame system, over a number field with a nonreal embedding. Under nonalgebraic monodromy choose actual relations and short fundamental solutions, then apply the transcendence criterion to get a space of coefficient forms in one common window wN. The zero estimate independently bounds the dimension of such forms (positive gap c(wN)^n). The criterion is run with c/6; choose its parameters and the zero-estimate constants BEFORE growing N. The finite jet conditions are pulled back along a surjective versal quotient: use exact ideals and powers of the maximal ideal, plus a fixed pullback norm bound. Evaluate multilinear tensor combinations on the same fundamental solutions; the accumulated exponential losses are paid by starting with tolerance exp(-(T+1+n beta)N). Feed these actual pulled-back jets into the zero estimate; rank contradiction closes algebraic monodromy. The source invokes substantial transcendence and zero-estimate lemmas; do not assert their analogue for an arbitrary problem without deriving it. Reuse the *architecture*: a bad object gives many jointly small independent tests, a separate rigidity theorem limits all such tests, and an explicit parameter/precision budget makes their intersection empty. No comparison of independent upper/lower examples suffices.


<a id="mechanism-27"></a>
## 27. Compare a center and every boundary point using a single flag and exact offset averaging

[ATC VI, `thm:recognition`, `periods:two-times`, `periods:center-bound`, `periods:terminal-bound`, conclusion of theorem](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex), lines 72821-73104.

A missing period yields a graph of sections with a nonzero central term and higher-order vanishing at terminals. Build one fixed flag Sigma invariant under admissible shears of the actual global matrix readings. Two presentations of the *same* graph give a central upper pairing B-delta with delta≥gamma>0 and a terminal lower pairing B. The source uses two times and smoothing a common layer: with T'/d=d/T→0, normalized pairings of smoothed flags are squeezed between long-time lower and short-time upper comparisons. On bounded scores the smoothing error is O(A³/(d/T')); remove clipping using uniform square tails. At the center use Sigma+N_x=V_0, at terminals Sigma=S_x+V_0 with superadditive pairings; the fixed-shear pairing is unchanged. This controls signs without formally subtracting a flag.

Independently a mean-value inequality gives the central pairing ≥ averaged terminal pairing, but terminal layers have larger depth d_t, weight eta=d_c/d_t. Sum over the finer mesh and sort terminal starting depths by offsets modulo d_t. The repeated-layer multiplicity 1/eta cancels eta EXACTLY. On one finite score grid expand the product as single indicators (marginals match) plus joint upper-tail indicators with positive coefficients (mean-value compares every joint tail). This proves the required mean comparison despite signed scores. Choose the grid so each limiting approximation error is < gamma/3, with uniform tail/transport bounds; select a terminal/offset at most the average and contradict the strictly positive gap. This is a concrete proof technique for gluing irregular pieces and incomparable geometric/arithmetic scales, not an assertion that discretization automatically cancels errors. Require the invariant flag and actual rank/mean-value inequality, positivity of joint indicator coefficients, exact offset multiplicity, and gap retained on the common normalization. In an algorithmic application, also pay finite grid and probe construction costs.



<a id="mechanism-30"></a>
## 30. Schedule tolerances backwards so fresh-error costs remain independent

[ATC VII.A, `stability:box-error`, `stability:cell-recurrence`, proof of `stability:descent`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex), lines 38774-38927.

Separate propagated old error from fresh error:
e_(s+1)(q) ≤ C(h)(e_s(q+1)+epsilon)+C_* mu((p_(s+1),p_s]).
The source's key is C_* independent of geometric movement h: use a cone triangle whose new cokernels at degree ≥q come only from the input band, estimated directly by a uniform evaluation bound, not by iterating the propagation factor. At every desired terminal tolerance eta, first choose a phase radius rho so C_* times its band's measure<eta/3, then choose h small enough for that radius, then demand the preceding and attaching errors≤eta/(3 max(1,C(h))). Continue selecting backwards through finitely many attaching degrees. Execute forwards from the exact zero high-degree error. Sum movement budgets, keep continuity thresholds and one fixed deciding probe. The actual errors vanish below every phase and the cut inclusion follows by the preserved diagram and cone test. This avoids a circular request to choose h after tolerances that themselves require h. If fresh and old errors both multiply by unbounded C(h), shrinking the band first may fail. For algorithmic claims backwards tolerances must have polynomial bit cost; mere convergence is not enough.


<a id="mechanism-33"></a>
## 33. Use a bounded energy and adaptively reveal coordinates until a global gain would violate the budget

[ATC VII.B, `receivers:obstruction`, `thm:receivers`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex), lines 48920-49277.

The source assumes a persistent score width ≥sqrt(R)/H across R hidden matches; K independent repetitions each yield a mean response b. Grade by recorded matches, paying width loss O(c sqrt(s)) after s reveals rather than O(cs), using simultaneous sign involutions and common answer filtration. After rescale c=L0 sqrt(K), at every reveal maximize D_0(G)-dist(P,G)^2/2 on a common clipped convex domain; energy bounded O(c²R), optimized width remains ≥c sqrt(R)/(4H) for s≤alpha R. Select the row/order of maximal EXPECTED energy gain. Some stage before alpha R has every next reveal costing O(c²). At that stage project the graded optimizer to the conditional diagonal cone independent of the unrevealed row's direction. The distance penalty contributes t0²-2ct0, absorbing O(sqrt K)t0 cross-error. At the actual partner, two opposite degree movements sorted in opposite score orders give negative width charge E[A_i^* W(G,w_i)]. At all other slots the fixed conditional reference Q permits the dimension-saving value AND optimizer stability estimates (32); the common baseline supporting bracket averages nonpositive by projection. Sum two energies, obtaining each row cost≤Cc². Normalize one-copy responses to common mean theta b, independence gives root-mean-square O(sqrt(KR)) fluctuations. Sum all rows and insert width lower bound, yielding b sqrt(K)≤C(H). Choose K=ceil(J/b²) with J>C(H)², order error tolerances at fixed presentation and fixed K, and contradict. Disjoint-sum alternative derives the same bound directly from centered independent slope variance. This is a global obstruction from adaptive progress paths, not a case enumeration. The source allows huge M and chooses maxima over finite alternatives; before using in a complexity proof, bound M, oracle cost, record width and number of directions uniformly polynomially. This is particularly valuable when guessing a constant exchange radius would discard needed witnesses.



<a id="mechanism-38"></a>
## 38. Convert a large crossing set to a common rank/height budget

[GLN, GaussianModel/Foundations/Orbits/Bezout.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Orbits/Bezout.lean), `exc_top_multiples_sup_le`, `bezout`, `IsBump.crossings`; [Orbits/Primes.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Orbits/Primes.lean), `exists_periodic`.

Two disjoint-support profiles with total normalized integral k give disjoint subobjects whose ranks sum to k, via rank join/meet and profile additivity. Move both away from shared support by one site permutation; the section functor preserves their intersection. Riemann–Roch lower bounds their section ranks by k' times rank minus actual height. Since the sections remain disjoint, their total excess is bounded by the SUM of the two heights, not by number of crossings. For any finite set of periodic orbits, approximate continuous crossing density from below by stair functions on a fine partition of each period; choose ONE width k' sufficient for every cell, use the area bound and simultaneous finite excess inequality, sum and remove approximation. Normalize the two bump scales with total integral fixed, then use the crossing identity to get main-square correlation plus O(sqrt(exp(time))). Recurrence separately associates almost all primes to positive periods: Markov bounds exceptional evaluations, forcing existence of a periodic evaluation at every sufficiently good prime. Independence prevents overcounting. This mechanism explicitly supplies a global incidence budget from disjointness plus a lower section rank, not from approximate geometric area alone. The source's analytic/curve existence and area bounds are prerequisites; the inequality is not universal on arbitrary graphs. A related converse (Orbits/Converse.lean, `sparse_rest`) smooths by a positive tent kernel with uniform positive minimum over one window, transfers the common energy bound to counts; a separate lower averaged estimate on the prime error is necessary.



<a id="mechanism-44"></a>
## 44. A finite polynomial moment witness contradicts a uniform upper support bound

[ATC X.A, `moments:insertion`, `thm:kernel` proof](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/X.A/paper.tex), lines 19844-20021.

Assume failure of simply connected kernel. A finite cover and nonzero kernel character supply a positivity condition: a prime statistic X almost never exceeds L. Fix a finite polynomial P so that E[(L-G)P(G)^2]<0 uniformly over the permitted Gaussian parameter rectangle, then choose enough moments (even b with deg((L-X)P²)≤b-1). Enlarge family rank m only AFTER fixing b. Prove moment convergence for this statistic; no full distribution convergence required. In the source's moment insertion, expand logarithm of normalized local ratio through second order: denominator cancels old quadratic terms, leaving w(c_p A_p-d_p)+w² c_p²/2+O(p^(-3/2+3delta)), absolutely summable at delta=1/16. Only mixed first-trace term needs independent cancellation, supplied by mixed prime estimate rather than absolute bound. Hence the finite polynomial expectation tends to strictly negative limit. But integrand is nonnegative on X≤L; bounded b-th absolute moment and Holder bound negative tail by O(Pr(X>L)^(1/b))→0. Contradiction. This is transferable to a conjectured compact support, alternative feasibility obstruction or sign condition: choose a low-degree polynomial whose square concentrates in forbidden region, establish finite MOMENTS jointly and uniform tails. Verify moments of sufficient degree and a strict margin; mere weak convergence does not control polynomial tails.


<a id="mechanism-45"></a>
## 45. Make an unbounded linear shift contradict a uniform cost lower bound while controlling initial and tail tests jointly

[ATC XI, `count:bound`, `cor:lifting`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XI/paper.tex), lines 35394-35650.

Independent affine extension columns give kappa=n s shared translation coordinates. Translation cancels on a relative graph, so spectral mass depends only on the linear part (nm) while thermal derivative counts kappa plus active dimension. To force their inequality take arbitrary shift h. Choose beta≤exp(-2h) and initial finite sensor segment with tail weights sum≤exp(-2h). In the same system interpolate Y,W along geodesic fraction h/B, B large chosen AFTER fixing initial segment; joint convexity of entropy in state/log precision pays initial tests at precision multiplied by exp(2h), and the state error O_beta(B^1/4)*h/B→0. Cannot extend this initial bound to tails by summability because the error is independent of v. Use a second state X_L with bounded zero-precision response. Add SAME auxiliary noise, split Y and interpolated Z against SAME X_L and retract, preserving contraction of distance and raw heights. The two-output price bound must include a lower bound on the discarded output BEFORE retraction. The conditional entropy on retained output is bounded by min{eta_Z(2v),eta_XL(2v)} (send either input precision to zero), so initial large-precision bound and derivative-at-zero response bound now hold at the SAME retained point. Tail plus heavy costs after shifting are bounded by exp(2h) times (beta+tail)*response≤C. The price lower bound yields -1≤(sqrt(p(d_A+nm))-p)h+C with C independent of h. Arbitrary h forces p≤d_A+nm; subtract active dimension to get ns≤nm. This is an actual closure via incompatible linear rates, with paid quantifier order and simultaneous tail control. A signed conservation law alone is insufficient if its remainder grows with h. Companion exact sequence consequence: defect delta(B)=delta(A)+delta(C)+dim coker(H_f^1(B)→H_f^1(C)); vanishing nonnegative defects forces actual lifts, not merely matching Euler factors.

<a id="mechanism-64"></a>
## 64. Bound the number of global alternatives by orbit openness and degree; eliminate each with one marked test

[ATC XXIV, `finite:bound`, `finite:test`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIV/paper.tex), lines 1169-1300.

Bounded semisimple positions with given exterior are conjugate in GL(V) by linear recovery. For E8 on Lie algebra V of dimension n=248, target is common stabilizer of Killing form B and bracket trilinear form Q. Candidate conjugators g satisfy quadratic/cubic equations requiring pullbacks g*B,g*Q invariant under fixed representation. Two changes preserve target conjugacy class: left D and right centralizer C. Any tangent Ag to the candidate variety satisfies A−hAh^-1∈Lie D for all h in compact closure. Average over that ONE group: average is in g Lie(C) g^-1 and difference in Lie D. Hence tangent equals orbit tangent, orbit smooth and open, each irreducible component has at most one orbit. To count components before deleting singular matrices, assign 3^dim(X) deg(X) to each component; a genuine hypersurface cut of degree≤3 drops dimension one and increases total degree at most three, while a contained component is unchanged. Sum never exceeds 3^(n²). Invertible components dimension≥249 by the free action of C^×D. Thus at most 3^(248²−249) candidates. For each wrong global class choose a failing marked place; ONE joint request matching every selected place excludes all wrong classes at once. If original image Zariski dense, normalizer induces an inner automorphism and candidate unique already. This can replace infinitely many tests by a finite obstruction bank when algebraic equation degree and orbit dimension are controlled. It is a conditional transfer criterion in source, NOT unconditional existence of automorphic occurrences: needs a single matching candidate for each finite marked set. The explicit bound is enormous; for a complexity goal growing n it is not polynomial.

<a id="mechanism-69"></a>
## 69. Amplify one missing constituent or relation into an exponential growth-rate gap

[ATC XXIX, `weighted:two`, `ending:agreement`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex), lines 76015-76149,76372-76455.

For positive weighted alphabet with series A(z) having A(r)=1, PBW and tensor algebra give product_i (1−z^i)^(-b_i)=1/(1−A(z)) for free Lie degree dimensions b_i. A simple closest positive root, unique on boundary because cost-one letters, yields b_i~r^-i/i by log derivative and proper-divisor bound. If pure kernel N nontrivial, retaining only N-invariant letters strictly lowers A(r) by joint faithfulness, hence its root moves to larger r_P. This already detects finite pure kernel. If all pure grades retained but some extension missing, prounipotent kernel has a first nonzero homogeneous relation f of cost j. Initial ideal contains f and all its brackets at every later truncation. Choose lexicographically first nonzero word w of f, length m; rewrite every occurrence of w by other terms increasing lex order, terminating since finitely many words at fixed positive cost. No confluence/unique normal form needed for UPPER bound. Even words avoiding w only in aligned disjoint blocks have generating function (1+A+…+A^(m−1))/(1−(A^m−z^j)). At r_P denominator positive r_P^j, thus convergence at s>r_P yields O(s^-n) upper bound for quotient Lie dimensions by faithful enveloping embedding. Strict exponential gap, despite just one omission. Independent pure upper bound and torsor period transcendence estimates transfer growth gap uniformly to any place. Consequently subexponential relative agreement of entire period systems implies exact agreement only under these structural inputs. Reuse when a finite obstruction or one forbidden pattern can recur in all words: find actual terminating rewrite in graded algebra, count relaxed avoidance with a strict generating-series radius margin, not just a finite table loss. Note counting fewer words at an exponential rate does not by itself imply polynomial growth or polynomial selection.

<a id="mechanism-71"></a>

## 71. Multiplicative mesh with support and dominated convergence

**Source:** GLN, AbcConjecture/Foundations/WittJets/ExactJets/StepFunctionDensity/GeometricGrid.lean, step_near, step_le, tendsto_step, tendsto_integral_step, exists_cells.

**Construction and closing step:** Choose a ratio grid on [2,p/2] and keep only entire cells inside the open target U. At a point away from the countable mesh endpoint set, eventual cell containment follows from openness, and relative distance to its sample point is at most η times the point. Disjoint cells give a common bound C and vanish outside U. The countable endpoints are null for log measure, so dominated convergence gives squared-error convergence over the whole domain. Use the eventual error bound and geometric constraints simultaneously to select one finite mesh.

**Transfer gate and cost:** Needs openness, boundedness, pointwise continuity at almost every point and finite dominating integral. For algorithmic use derive an explicit common modulus and complexity of support membership; convergence alone gives no polynomial mesh size.

<a id="mechanism-73"></a>

## 73. Common robust test budget before choosing a geometric stage

**Source:** GLN, GaussianModel/FormsAsCovers/MainTheorem/Robustness/GoodTest/RobustnessTheorem.lean, decides_of, exists_decides.

**Construction and closing step:** Start with both sign-specific good-test witnesses. Reserve max slack and max A; choose a large convex divisor V dominating both test functions and small positive y to fit yH+V in the same bounded ample interval. Intersect the countable eventual good tests, stable transformations and inverse pulls via frequently_stable. For each prescribed z, use cone convexity to exhibit (eN)Z−Nz in the original bases when e exceeds the slack. Transport bounds to the enlarged common slack with deep_le. This yields a single stage and one degree-decision witness valid for both sign readings.

**Transfer gate, cost and test:** Only use with cofinal stability under the identified transforms, convex base closure and uniform domination. Countably many eventually claims need the precise filter/countable stability theorem; taking a maximum of finite thresholds is not justified for arbitrary infinite families. A finite pair of thresholds 3 and 5 has simultaneous stage 5; thresholds j for all j have no finite common stage.

<a id="mechanism-85"></a>

## 85. Excess monomial dimension with a leading coordinate, then remove a common factor

**Source:** GLN, AbelianVarieties/IsogenyEstimate/AuxiliaryPolynomial/BoundedRelationReduction.lean, unit_of_dvd, ratRel.

**Construction and closing step:** A nonzero Bézout combination independent of the last variable w and a pure leading monomial of N of full total degree force every common divisor to be a unit: degree in w of divisor is zero, and degree additivity then forces total degree zero. Fix k=D·12^9, a=kδ^43; use monomials M_f supported below w with each exponent<a, and Ψ_{j,f}=M_f b₀^j for j≤k. Their number (k+1)a^w strictly exceeds the quotient count D(11a+1)^w≤ka^w, so elimination supplies a nonzero coefficient kernel. Collect coefficients into polynomial P(T); injectivity of the monomial indexing proves P≠0. Remove the maximal power T^r; coprimality permits cancelling b₀^r modulo N. The constant coefficient of the remaining polynomial is a nonzero eliminant supported strictly below w, and all degree bounds explicitly propagate.

**Transfer gate, cost and test:** Requires domain, full leading monomial, actual finite quotient count and coprimality. With fixed 10 variables the monomial bound is polynomial in δ, not necessarily in log δ or a variable number of coordinates. Example x²−y and x−1 eliminate x with y−1=(x+1)(x−1)−(x²−y). A hidden common factor blocks cancellation.

<a id="mechanism-89"></a>

## 89. Choose the coefficient place by compactness and multiplicative amplification

**Source:** GLN, ArtinConjecture/AllFieldsProofs/EveryField/Automorphy/DualTwist/PolynomialDensity.lean, map_idem_compl, map_idem, exists_seq.

**Construction and closing step:** Let T be the finite set of places over p. If the complement idempotent has nonzero image in the target field, it maps to 1. Construct an integral finite adele y equal to p⁻¹ outside T and 0 on T; then p y id_{Tᶜ}=id_{Tᶜ}, forcing |σ(y)|=|p|⁻¹>1. Every y^k stays in the compact integral adeles, so its continuous image is uniformly bounded, contradiction. Hence σ annihilates complement and preserves T. Use finite support T to build 1+id_T j! X tending to identity; determinants are identically 1 outside T and eventually units at all finite T. The inverse can then be constructed jointly, producing actual invertible approximants.

**Transfer gate, cost and test:** Needs compact source integral subring, continuity and target norm |p|<1; a bounded one-off y does not suffice without closure under powers. Toy compact unit circle cannot contain a multiplicatively closed image with a modulus>1. No polynomial j bound follows from convergence alone.

<a id="mechanism-91"></a>

## 91. Inject each marked root into a bounded set of transverse exit roots

**Source:** GLN, ZilberPink/Khovanskii/Rolle/Rolle.lean, ne_zero_of_deriv_pos_at_zeros, rolle_card_le_three_mul; Iteration.lean, khovanskiiChainBound_of_rolleStep.

**Construction and closing step:** Follow a common vector field from each regular marked root until leaving a region defined by three positive tests: oriented derivative J, nonvanishing coordinate velocity v_j², and a sphere cap R−Σx_i². All other equations are preserved along trajectories. Prove no two marked roots reach the same exit: uniqueness of the backwards trajectory plus positive derivative at each zero of εv_jg forbids a second interior zero. Each exit belongs to one of three transverse boundary systems with degree control and invertible Jacobian, so count≤3B. Rolle-step induction decreases chain length q by moving one variable, raises dimension N by one preserving N+q≤S, and explicitly pays degree growth (8S)^q and count (6S)^q.

**Transfer gate, cost and test:** Need actual trajectory existence/uniqueness, transverse exit, bounded region, degree/jacobian control and sign separation. Example f(t)=t has one oriented root on a line; f(t)=sin t has multiple roots because not every zero has positive derivative. The paper’s bound is enormous when S grows, not a polynomial-time root enumeration.

<a id="mechanism-97"></a>

## 97. Amplify an approximate selector by majority polynomials with explicit outside growth

**Source:** ATC XX, poles:records proof (7038–7102).

**Construction and closing step:** Use F_k(w)=Σ_{b=k}^{2k−1} binom(2k−1,b)w^b(1−w)^{2k−1−b}; it vanishes to order k at zero, has 1−F_k(w)=F_k(1−w), and represents majority success on [0,1]. For small complex |w|≤2^{−10D}, coefficient absolute sums yield bound 2^{3k−1−10Dk}. With k=ceil((A₁+3)n/D), n=ceil(log₂X), composing original low-degree record selector P gives error ≤X^{−A₁} while controlling both whole-disc values and prime-power degree by X^{C₁}. Explicit bit-bounded samples realize this polynomial in the shared lattice. This converts weak separation into arbitrary power accuracy without ignoring growth in the full ambient domain.

**Transfer gate, cost and test:** Requires already-charged original selector gap, finite record and bounded coefficient/degree, and actual global outside-record bound. Example F₂(w)=3w²−2w³ maps 0.01 to 0.000298 and 0.99 to 0.999702; at w=10 its magnitude is 1700, illustrating why outside-domain cost matters.

<a id="mechanism-98"></a>

## 98. Delayed correction preserves existing exact jets while adding new labels

**Source:** ATC XVIII, proof of interpolation:theorem (2595–2670 and further continuation).

**Construction and closing step:** Enumerate all labels, reserve thresholds n_k before choices with constants controlling the first k simultaneously; only activate a label when prime-shell error beats the necessary exponential constant and total variation is bounded. At step n freeze actual prime powers below n, replace the next unit-density interval by all real prime powers in the shell, and represent discrepancy by an entire compensator vanishing to order r+1 at every prescribed node. Its inverse-Laplace density is supported at ≥40n and decays with margin e^{−20n+dy}; start new labels with such a tail correcting the already frozen finite prefix. Iteration changes no previous prime choices or jets, and the tail estimates provide a summable convergence budget across fixed compact discs.

**Transfer gate, cost and test:** Requires the actual shell simultaneous approximation and exact delayed interpolation lemmas, not arbitrary density assignment. Nonuniform thresholds by finite list yield existence, not a polynomial algorithm; do not conclude effective speed without a uniform rate. Finite Taylor correction divisible by ∏(z−z_i)^{r+1} preserves jets exactly but does not alone control inverse-Laplace support.

<a id="mechanism-102"></a>

## 102. Order two interdependent induction claims by an intrinsic complexity rank

**Source:** ATC XXI, endpoint:finite, conclusion:induction, proof of intro:all (104708–104966).

**Construction and closing step:** At each root count d, establish property (1) everywhere tempered from almost everywhere for all groups/fields/centers of count d before establishing (2) genericity implies almost everywhere tempered at any such group. Strict smaller root subsystems and proper Levis are paid by induction. In exceptional E types the ordinary comparison uses smaller-root dimensions 40,72,126<72,126,240; prove it before (1). Establish convergence of the integrated test even for the nontempered unitary representations by compact graded lifts and an L1 norm bound. For folded diagrams run a second induction after the first has globally settled the possibly larger parent groups. Change fields in the right order: first power Frobenius to kill torsion in the finitely generated root-value group, then create enough generic places.

**Transfer gate, cost and test:** Use a lexicographic or staged well-founded order and explicitly prove every dependency decreases it or is a separately established parent. Same-rank calls to the unpaid property are circular. A→B at rank n and B→A at rank n is invalid; A_n using B_{<n}, B_n using A_{≤n} is valid, if bases and coverage are proved.

<a id="mechanism-103"></a>

## 103. Isolate one exceptional weight in an exact nonnegative count

**Source:** ATC XXII, transfer:four-test proof (161393–161451), transfer:partial-average.

**Construction and closing step:** Remove a noncentral exponent using a proper Levi, already covered by lower-type transfer. A bounded witness with positive-dimensional centralizer likewise reduces via a cocharacter. The remaining bounded elliptic witness has the exact prescribed tuple; a proper induced Levi would fix an extra split direction in the adjoint, contradicting ellipticity. Hence existence is equivalent to positive discrete count. Every nonidentity insertion has a proper smaller centralizer and weight 1; each identity has common remaining weight h(x). Summing gives N−R+Rh(x), where R>0 and N−R≥0, with equality exactly if all centralizers trivial. The only unpaid case is h(x)=0 on that residual locus. To average further, first project onto invariants of the kernel of the symmetry action, where the weight is constant on cosets.

**Transfer gate, cost and test:** This is explicitly a reduction in the cited source, not unconditional transfer to all exceptional targets. The count supplies a rigorous place to focus a positivity proof only when all other contributions and the exact occurrence correspondence have been paid. For N=7,R=3 and h≥0, count≥4; for N=R=3 it is 3h and can vanish.

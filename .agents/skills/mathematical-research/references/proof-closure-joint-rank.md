# Joint rank, selection, and stable projections

Read the [decision guide](proof-closure-mechanisms.md) first. These are source-traced mechanisms; apply their stated hypotheses and charge all costs in the receiving theorem. IDs are stable across the collection.

<a id="mechanism-5"></a>
## 5. Saturate the frame potential to obtain an actual full-rank witness

[Paper II, `thm:dimension`, `basis:moments`, `basis:full`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex).
Prove a **pointwise** rank ceiling for Gram matrices on one common law.
Independent signs isolate the trace and the squared Frobenius norm:
$$
\mathbb E_\epsilon(\epsilon^T G\epsilon)^2
=(\operatorname{tr}G)^2+2\|G\|_F^2-2\sum_i G_{ii}^2.
$$
Use the actual coupled arithmetic label moments, including their signed
correction terms, to upper-bound the frame potential. In the source
$\operatorname{rank}G_m\le4a$ and $\mathbb E\operatorname{tr}(G_m/m)=a$;
second moments give $\mathbb E\|G_m/m\|_F^2\le a/4+o(1)$. For the $4a$
eigenvalues padded with zeros,
$$
\mathbb E\sum_j(\lambda_j-1/4)^2
=\mathbb E\|G_m/m\|_F^2-a/4\to0.
$$
A missing dimension contributes at least $1/16$. Hence full rank occurs
with positive probability, and finite principal-minor selection plus
condition-number exhaustion produces one fixed basis event. Independently
repeating events gives an exponential failure bound, if their probability
and independence are supplied. The source obtains the common moment law
before the limit; an average Gram matrix alone may be full rank while
every sample has rank one.

Transfer test: with rank ceiling $b$ and mean trace $b$, an upper bound on
mean squared Frobenius norm $b+\varepsilon$ implies probability of missing
rank at most $\varepsilon$. For rank-one samples $b e_i e_i^T$, the average
matrix is $I$ but the second moment is $b^2$, not $b$. To turn positive
probability into deterministic polynomial selection, independently prove
sample generation, a quantitative bound and an effective witness rule.


<a id="mechanism-6"></a>
## 6. Glue using a third copy and remove only diagonal defects

[Paper II, `basis:triple`, `forms:average`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex).
For invertible local basis Gram blocks $B_i$ and mixed blocks $B_{ij}$,
the transition $T_{ij}=B_i^{-1}B_{ij}$ is an isometry when the two bases
lie in a common PSD rank-b Gram space. Put THREE bases into that same
rank bound: then $T_{ij}T_{jk}=T_{ik}$, including the inverse law. This
constructs the cocycle and common action; a separately selected isometry
for each pair need not satisfy it. Test with three one-dimensional bases:
transitions 1,1,-1 pass individual pair conditions but cannot come from a
common PSD rank-one Gram matrix.

When every independent off-diagonal pairing reads exactly the same vector,
while the internal norm has excess $\delta=q(P)-\|v\|^2$, averaging $n$
independent copies leaves the vector fixed and divides $\delta$ by $n$.
Only $n$ out of $n^2$ quadratic terms pay the defect. A third disjoint
placement also compares possibly overlapping placements without assuming
their independence. Failure test: if cross terms also carry the defect,
averaging need not shrink it. Establish the exact off-diagonal readout
and a complete target space before taking the limit.


<a id="mechanism-9"></a>
## 9. Preserve a shared history through adaptive choices

[Paper III, `thm:adaptive`, `adaptive:law`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/III/paper.tex).
When later settings depend on earlier observations, realize the decision
on the partition of the **actual** earlier scores. Inductively keep all
old test cylinders preserved by every future test, including tests joining
old and new clusters. Represent bounded functions of scores using the
common join/meet and clipped-image laws; apply fixed-setting construction
on each prior-score cell. Use a common mesh and prove uniform error across
all retained readings before gluing. The source builds a martingale
coupling of center with endpoint assignments: endpoint probability is
fixed conditional on the whole center state, and the entire vector of
readouts has the correct conditional mean. Matching individual means does
not imply this coupling; convex-order tests can reject it. Check every
branch boundary of the price range, fresh-state conditional law, and
preservation of earlier cells. For finite algorithms, include the actual
cost of finding, storing and using those cells.


<a id="mechanism-10"></a>
## 10. Force one common kernel positive and zero by different charts

[Paper III, `thm:count`, `count:rectangles`, `count:transfer`, proof of `thm:count`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/III/paper.tex).
The source works on a single physical triangle $y+qz\le d$, $d>q$, with
two chart descriptions and identical vanishing conditions. In the first
chart, support on $z\ge1$ has positive area $(d-q)^2/(2q)$; strict
height and path inequalities put this entire region inside the common
kernel. A quantitative chart transfer preserves positive kernel density:
partition into thin grades, bound the actual lost area and select a new
full grade by averaging. In the straight chart, interpolate first only
on $z<s$; sufficiently many disjoint masks ($nu>d$) force that projection
to vanish. The surviving region now satisfies $y+z\le d-(q-1)s<u'$.
The second family of masks can therefore interpolate the other variable
across the whole remaining region, using $nv'>d/q$. It forces the SAME
kernel to zero. Neither interpolation family alone could meet its
full-domain width requirement under the height budget.

Reuse: find one lawful common object read in two ways. First give an
explicit strict lower bound from a concrete support, a transition that
preserves covered constraints and a uniform correction strictly smaller
than the lower bound. Then build a sequence of injective restrictions,
using each exact support reduction to enable the next. If the chart
transition preserves ambient area but not the constrained kernel, this
is not a contradiction. Test every endpoint, overlap, and independently
chosen label on the original object.


<a id="mechanism-15"></a>
## 15. Three paid comparisons give the fourth on one common frame

[Paper V, `transfer:pages`, `transfer:grades`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex).
Encode refinement of actual joint readings by a squared flag distance
measuring conditional entropy. In a two-by-two diagram of low/high
frames and extra slots, pick shifts so three matching windows lie in a
proved aggregate low-loss region. Average their nonnegative losses to
choose one shared shift for all three. The source's actual fourth-corner
lemma pays the fourth comparison on the same slots. A maximal-interval
argument and compact endpoint control extend coverage to all positive
window centers; then shared low frame, two widths, exact radix and
specializations transport to any prescribed local relative shift.
Use this when the missing conclusion is a uniform local bound but the
available bound is only averaged elsewhere. Construct the frame and
prove the fourth-corner inequality on the actual objects; choosing
separate optimizers for three corners destroys the needed comparison.
The existence of such a diagram is an obligation, not a general law of
averages. A diagonal 2x2 table can have three small entries and one large
entry unless a joint constraint actually controls the fourth.


<a id="mechanism-24"></a>
## 24. Match a whole functional calculus by one fiber permutation

[GLN, Results/AllFields/SatoTate/Weights.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/AllFields/SatoTate/Weights.lean), `exists_perm`, `split_weights`. Equality of two finite multisets of labels gives equal cardinalities of each fiber; assemble fiber bijections into one permutation P. The SAME permutation intertwines diag(g(label)) for EVERY function g, since each nonzero matrix entry matches equal labels. Use block lifts to match the multiplicities in the common parameter before constructing P; group conjugacy then transports all trace evaluations, not just one given spectrum. For multiple simultaneous labels use fibers of the joint label tuple; independent marginal permutations may conflict. This is exact, constructive for a finite explicitly given labeling, and costs only sorting/matching plus reading all labels.



<a id="mechanism-25"></a>
## 25. Force a common constituent by bounded-intersection sunflower

[ATC VI, `fields:twist`, `fields:common`, `thm:fields`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex), lines 28790-28937.

Build probe objects C_i of rank h d. They contain the desired unknown simple V of rank d exactly once; use different marked split primes and ramified scalar twists on one sheet so the unwanted constituents of C_i cannot coincide with any other C_j. Pairing preservation transfers the exact pairwise multiplicity inner product 1 to probe objects in the receiving category, but their common constituent is not yet identified. Frobenius reciprocity gives each constituent rank at least d, hence at most h distinct constituents per probe. Choose h²+2 probes. Among those meeting the first, at least h+1 share one constituent X (pigeonhole); their other constituents are pairwise disjoint because all pairwise intersection multiplicities are exactly one. Any remaining probe missing X would need distinct constituents to meet all h+1 disjoint remainders, impossible. Thus every probe shares X with multiplicity one. For any further test H, choose more than dim H fresh probes, with independent unwanted marks: some remainder cannot meet H. Pairing with that probe reads precisely the desired multiplicity. Dimension conservation then forces equality of constituent dimensions and no hidden summands. Adapt when two probes alone give an arbitrary local identification, yet global rank/capacity forces the common intersection. Require genuine pairwise intersection one, a uniform capacity bound and admissible fresh probes; mere pairwise nonempty intersections do not suffice. This proves uniform availability of one common constituent with O(h²) probe objects; constructing and representing the probes may have other costs.



<a id="mechanism-28"></a>
## 28. Simultaneous projections by Cauchy mixing and binomial concentration

[ATC VII.A, `flags:window`, `flags:project`, `aintro:sections`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex), lines 298-405, 843-1054.

Track the entire depth profile g_Q(t) of a lattice quotient rather than its total rank. Truncated lengths are integral_0^s g_Q; subobjects and quotients decrease the profile, complement reverses depth, independent tensor factors multiply profiles (via min of elementary divisor lengths). Flat through a window gives exact tensoring. To attain a single common projection of rank k on every prescribed cut, put B in a different position in each of m copies of B^⊗m, normalize the extra factor to rank one, and mix by a rational Cauchy matrix 1/(i+j), all square minors nonzero. Keep a=floor(km/r) outputs. On the product-grade cut positions S, the minor ranks are min(a,|S|); sum over the binomial law Z~Bin(m,alpha), where alpha is relative input rank. The deficit from the ideal min(k,|U|) is bounded by r/(4 sqrt(m)) plus rounding r/m. Apply the same mixing matrix to short shifted windows at every depth and use complement and right-continuity; integrate the deficit and take a common rank-preserving limit with all diagrams. A preserved nonnegative deficit of mean zero vanishes on evaluation support, hence one nested projection works jointly. Finite-resolution products of sections factor through the sum of the tensor-extended quotient kernels; exactness and surjectivity give compatibility with all partitions. This is a construction, not a general assertion that equal ranks identify subobjects. In a finite algorithm the m tensor amplification may be exponential in m; prove actual cost or replace it with a succinct construction before claiming polynomial selection.


<a id="mechanism-29"></a>
## 29. Turn a rank plateau into a certificate or an improving block tree

[ATC VII.A, `stability:insert`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex), lines 37958-38077.

For a collection f_j:X_j⊗Y_j→Q, under right exact tensoring and passive exact size-scaled extensions, let r be the supremum normalized image size of legal rows of insertions. Take a near-optimal row B with image b≥r-delta. Set V_0=0, U_ji=pr_j(B^-1 V_i), V_(i+1)=sum_j f_j(U_ji⊗Y_j). Extend old arrows by identities on fresh factors. Keep Y_j independent of the whole-row-dependent U_ji. If V_i escapes im B, construct a legal block triangular matrix on a tree of depth i: diagonal B at every vertex, insertion from child input to parent output. Descendant inputs recursively cancel diagonal outputs in B^-1 V_(i-1), so root-supported outputs contain im B+V_i. Projection away from root contributes at least (k-1)b for k vertices, while total rank≤kr by definition of r. Thus excess root rank≤k delta, where k is bounded at fixed depth and fixed covers. Meanwhile sum codim(U_ji)≤b-|V_i∩im B|. Some of the first n steps has growth≤|Q|/n; at that step image plus discarded-input cost≤r+C_n delta+|Q|/n. Send delta→0 then n→infty to prove the exact minimax formula. With repetitions the codimension cost multiplies by N; if no finite N attains a strict lower bound, selecting failing N slowly forces vanishing codim yet small image, contradiction. This is a generalized Wong-sequence/compression-space certificate, potentially useful for structured selection. It does NOT imply a polynomial-time optimizer without an explicit bound for the iteration, tree size and representation of allowed rows. Elementary test: if all f_j land in one fixed proper subspace, taking every U_j=X_j gives precisely that rank cap.


<a id="mechanism-31"></a>
## 31. Control a long-window kernel by short windows; turn a rational circuit into one polynomial graph

[ATC VII.A, `flags:column-ranks`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex), lines 16638-16726.

At merged parameters y=b compare the polynomial graph of the actual operator to that of y near b, through duration sQ where Q measures contact. First take infinite duration at separated lags, then s→0; never interchange unrelated limits. A square map invertible after merging is close to invertible through sQ/N for fixed N as the contact scale tends to infinity, then N→infty. Subdivide the original window into N grades; each grade of the full kernel injects into the corresponding short-window kernel. Its relative length is bounded by the common short-window relative bound, not N times that bound. Equal source/target rank handles cokernel. For any legal circuit introduce intermediate variables including inverse outputs; assemble Tz+Bx=0, y=Cz+Ax with polynomial entries. T is square invertible by ordered elimination wherever circuit legal. Rank of the joint equation/output block minus rank of equation rows equals rank of the solved image. Thus polynomial joint-graph bound transports to every legal rational circuit without separately estimating each inversion. Test that every inverse remains legal on the merged family; a pole can destroy the transfer.


<a id="mechanism-32"></a>
## 32. Get a dimension-saving optimizer stability estimate by refining ALL directional chains jointly

[ATC VII.B, `receivers:potential`, `receivers:laplacian`, `receivers:sphere`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex), lines 48494-48792.

On a rank-flag CAT(0) space maximize Psi_x(G)=sup_J(d_x(J)-dist(G,J)^2/2). Strong concavity and upper semicontinuity give one optimizer P_x and a loss≥dist(J,P_x)^2/2. Degree varies affinely with x∈R^M, with common Euclidean bound |L(U)|≤D mass(U); slopes/input scores bounded by S,B, T=1+S+B. To bound trace of Hessian WITHOUT factor M, use central optimizing bands of mesh h². On each band grade all 2M neighboring optimizing chains at x±he_j. Refine by successive Schreier meets/joins to one common collection of isomorphic subquotients. Supermodularity keeps total central deficit small. Every neighbor's derivative on one common piece I is the SAME vector z, |z|≤CDT rank(I); complete the square and sum both signs/directions, giving sum_j z_j²/r≤C²D²T²r, not M times the bound. Sum ranks, send h→0 at fixed M then neighbor mesh→0, derive 0≤Delta Psi≤CD²T² distributionally. Subtract CD²T²|x|²/(2M), use spherical mean; E signed increment≤O(1/M). Convex subgradient controls negative part O(1/sqrt M). Testing the CENTRAL optimizer at opposite movements using the same lifts, affine degree sums and strong loss bound imply E dist(P_±,P_0)^2≤O(1/M). Independent direction-wise estimates are insufficient. This gives an actual stability gain when the optimizer may switch discontinuously between strata, under the paid joint refinement and Euclidean bound. It is not an efficient computation of this CAT(0) optimizer by itself.

<a id="mechanism-58"></a>
## 58. Prove sharp common-carrier rank via faithful coefficient algebra and idempotent corners

[ATC XVI.B, `conclusion:coefficients`, `conclusion:minimum`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.B/paper.tex), lines 12424-12558.

For r independent rational extension directions between distinct absolutely simple objects U,V, a b-by-a extension matrix covering a basis attains a common source of rank a rank U+b rank V whenever ab≥r. Pullbacks by injections and pushouts by projections realize individual entries; sums/scalars realize all combinations. For a LOWER bound against arbitrary bigger mixed carrier D, take coefficient coalgebra C(D) and finite dual algebra A. Subquotient criterion proof: coaction embeds target M into dim M regular copies by counit; each output functional applied to source coaction is a comodule map to regular C, and their images span coefficient space. If C(M)⊂C(D), cover a basis by finitely many such images and pull back to their source sum, getting an actual subquotient. Thus all realized classes lie in Ext^1_A(U,V), which extends scalars via linear cocycle equations and quotient by gauges. Let J=rad A, lift rank-one diagonal idempotents e,f of U,V blocks in A/J. Exactness of idempotent image gives dimensions a,b on D. Faithfulness embeds fAe into Hom(eD,fD), bounding it by ab. Projective Ae with kernel Je gives Ext dimension=dim f(Je/J²e)≤dim fAe≤ab. Other weights or constituents cannot increase this capacity. Minimizing over ab≥r therefore proves sharp rank with constructive attaining carrier. This turns a global joint selection problem into one exact capacity bound on arbitrary candidates and a simple constructive saturation. Requires absolute simplicity and rational direction span, not merely counting scalar entries. For path-dependent extensions use mechanism 50 rather than summing independent pair counts.

<a id="mechanism-65"></a>
## 65. Recover occupied degrees via full-depth module and Koszul support

[ATC XXVII, proof of `pkt:main`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVII/paper.tex), lines 1542-1615.

Use the actual completed comparison to identify degree a+i with H^-i of Koszul K(u;M), not a signed Euler characteristic. Ordinary module is M/(u)M=N_tau, and nonzero N detected by a tame local test and a genuine packet summand. Nakayama gives M=0 iff that ordinary fiber is zero, and each occupied homology degree has nonzero ordinary fiber. If nonzero, M has full dimension of ambient B_0 and depth control; the source's interval lemma gives last index dim N_tau−h. Compute finite jets by the joint balanced product over deformation ring BEFORE taking dual; products of independent duals need not preserve torsion or relations. Deep tame levels detect free summand by finitely many generators of Whittaker projective; combine with p-adic exterior summands. When expected dimension dim R_r=h holds, the m equations extend to a system of parameters in complete-intersection B_0, regular on ambient and every nonzero M of full depth. Then higher Koszul homology vanishes, yielding concentration and full-depth quotient. Reuse when desired vanishing is cohomological: find actual complex, compare expected dimension via independent bound, use depth/regular sequence to kill higher groups. Dimension equality by itself, without full depth and regular sequence, does not force exactness.

<a id="mechanism-67"></a>
## 67. Generate an arbitrary joint determinant law from bounded word relations without dividing by factorials

[ATC XXVI.A, `finite:law`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVI.A/paper.tex), lines 624-714.

Work in free associative ring truncated above total degree N. Express 1+sum x_a as ordered product of (1+b_w w), integer coefficients b_w obtained recursively by comparing each degree with preceding product. Each new length corrects precisely that degree. Substitute t_a M_a, take determinant multiplicatively and truncate; top degree N gives det(sum t_a M_a) expressed entirely in sigma_i(w), |w|≤N. Substitute given readings into that formula for any number of letters. Every individual coefficient monomial in deletion/merging/permutation identity uses at most N active letters, so the finite list of universal relations on ≤N letters suffices independently of tuple size. Multiplication Q_(g_a h_b)(t_a u_b)=Q_g(t)Q_h(u) uses at most N letters from each list, and paired-word expanded length≤2N. Include identity element and polynomial normalization. Thus all tuples assemble into one multiplicative homogeneous law natural under scalar extension, uniquely by the free-ring factorization. Trace linear/cyclic by degree-one extraction; add mixed Cayley-Hamilton test with left probe h; dual-number identity yields Newton relation without arbitrary division. This avoids factorial denominators in finite characteristic. Reuse when polynomial law degree fixed but input tuple count unbounded. It proves finite local law suffices, not polynomial evaluation in N (word expansion may be huge).

Also see `comparison:finite-product` lines 97410–97528: span of generator words through length m²−1 is full word span (consecutive equality prevents further growth). Prefix tests with nondegenerate pairing extend to all words. For vector/half-spin ambiguity, separated u distinguishes orientation by nonzero product of differences; compare h u^{2a} for 0≤a<r, Vandermonde of distinct squared weights ensures at least one nonzero trace, forcing the missing sign character ε(h)=1. Continuity extends from generated dense subgroup. Both are explicit finite detection tests; number and construction of candidate words still need costing.

<a id="mechanism-68"></a>
## 68. Translate all matrix entries into traces with one fixed denominator, and retain integral cohomology by two-depth reduction

[ATC XXVI, `xord:lattice`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVI/paper.tex), line 291224; [ATC XXVIII, `ar:supply`, `ar:upper`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVIII/paper.tex), lines 116844-117025.

For semisimple global representation R, generated matrix algebra has perfect trace pairing over characteristic-zero coefficient field (positive multiplicities times simple matrix pairings). Choose one finite matrix basis of translates; every entry of R(h^-1) is fixed linear combination of traces tr R(gh^-1). Clear denominators once by p^a. At precision j+a use actual translated trace tests, then reflect membership by multiplication p^a to obtain all matrix entries at precision j. Fixed extension and weight bound across all depths enable inertia detection and semistability limit even if inertia representation itself not semisimple. Never use per-depth growing denominators without paying the loss.

For torsion cohomology H^i and H^(i+1) killed by pi^h, the image of reduction H^i(X,Λ/pi^(2h))→H^i(X,Λ/pi^h) is canonically the integral H^i(X,Λ): the extra next-degree torsion term maps by pi^h, hence dies, while genuine degree-i term is identity. Compatible readings at the two depths therefore act on actual integral cohomology, not an enlarged mod-p eigenspace. Impose bimodule multiplication identities before projection so the actual spherical algebra injects in quotient B/closure(IB); use a conductor element u with uB⊂U to create a stable common subspace where any comparison is forced to multiply. In multi-argument test, associated graded modulo short readings is exterior wedge^b of sign abelianization, giving binomial(n,b) upper bound; independent square-zero evaluation realizes lower bound, Nakayama lifts the same finite generators at every cofinal precision. This is a sharp joint-information capacity calculation, not a claim unary readings determine all higher ones.

<a id="mechanism-70"></a>

## 70. Equality saturation of norm and inner-product budget

**Source:** GLN, AbcConjecture/Foundations/JetTheory/Bands/BandFibers/Fiber.lean, fil_H₀, perp_b, regroup, fibre_eq.

**Construction and closing step:** Preserve norm under the degeneration. Suppose the candidate P is perpendicular to the base and its squared norm is at most its inner product with H₀. Compare the superadditive box sum of the degenerated barycenter b and P against the preserved norm budget of H₀. The original identity inner(H₀,b)=norm(b)^2 and monotonicity supply the reverse inequality; the equality criterion eq_of_norm_sq_le_inner₃ identifies d.fil H₀ with d.fil b ⊞₂ P. Squeeze.inner_eq_zero_of_steps transports orthogonality across stepped profiles; regroup the levels using the exact box associativity hypotheses. This closes the entire fiber splitting, not merely an inequality.

**Transfer gate and cost:** Check norm preservation, positivity, superadditivity, equality criterion and compatible gradings on one common carrier. A scalar energy bound alone does not imply the orthogonal splitting; approximate saturation gives no exact equality without a quantitative stability lemma.

<a id="mechanism-75"></a>

## 75. Minimal invariant multiset plus a rank-bounded completion

**Source:** GLN, Results/Clauses/GaloisRepresentations/LGroup/CyclicDescentReduction.lean, of_minimal, of_unitary, dim_le.

**Construction and closing step:** Induct on multiset cardinality; split off any proper nonempty invariant submultiset, and cancellation gives invariance of the remainder. In the minimal orbit, normalize one member by a unitary twist; the nonempty invariant filter of unitary members must now equal the whole. An invariant completion Y containing the orbit A, with rank Y≤rank A, has zero complementary multiset because every nonempty extra constituent has positive rank. To obtain the dimension comparison dim_le, start with a common restricted irreducible constituent detected by character independence. Build the nonzero whole intertwiner subspace S={X:R(i h)X=Xρ(h)}. The cyclic generator acts by X↦R(z)XA; an eigenvector has nonzero invariant image under every z^j i(h). Irreducibility forces surjectivity and rank≤width.

**Transfer gate, cost and test:** Requires invariant filter and genuine rank bound, not just a minimal orbit. Eigenvector may require algebraically closed coefficient field and finite dimension. Example a rank-2 orbit plus a positive rank-1 complement cannot have total rank≤2; if a zero-rank label is admitted, the cardinality conclusion fails.

<a id="mechanism-77"></a>

## 77. Exact conditional-rank slot and amortized staircase deficit

**Source:** GLN, Motives/AbelianVarieties/Shtukas/Scaling/LatticeTensorConditions.lean, Slot.len_cond, gap_cond, gap_eq_sum, gap_stair.

**Construction and closing step:** Use independent tensor slots k≤T with rk(T∩φX)=rk(T)rk X and the analogous equality for k. Construct cond(T,k,X)=k∨(T∧φX). Modular rank gives exact rk= rk k + exc(T,k) rk X; inclusion plus equal rank proves that cond preserves both meet and join. Therefore the directional gap multiplies by exc(T,k). For descending T_t, ascending X_t, and exc(⊤,T_t)≤μt, form the intersection of all earlier slots. Induct with the strengthened potential: current gap plus (μm−exc(⊤,T_m))(1−rk X_m) is at most μΣ_{t<m}(1−rk X_t). The extra reserve telescopes rather than charging μm at each step.

**Transfer gate, cost and test:** Requires actual independence and monotone flags, faithful rank, and one common carrier; a sum of separately measured ranks is insufficient. In U⊗V, k=U₀⊗V, T=U₁⊗V, dim cond=dim(U₀)dim(V)+(dim U₁−dim U₀)dim(X). With an arbitrary non-product k the identity may fail.

<a id="mechanism-79"></a>

## 79. Block embedding with independent-splitting trace identification

**Source:** GLN, Results/AllFields/BlockLifts/Embedding.lean, exists_block, IsBlockEmbedding.trace_block; IndependenceOfSplitting.lean, conjugate, lifts.

**Construction and closing step:** For each target index choose a finite bijection from the disjoint union of block coordinates using the exact sum-of-ranks identity; reindex block-diagonal maps to preserve the common group component. Each matrix entry is zero or one original entry, so the coefficient algebra remains algebraic. Local characters add under splitting; twist into unitary scalar blocks, verify semisimplicity of every coefficient span, and use Shapiro/Brauer–Nesbitt on each common stabilizer. This constructs a conjugating element with trivial right component. Trace invariance of any induced algebraic representation plus all-place character uniqueness then identifies the global lift independently of splitting.

**Transfer gate, cost and test:** Need full compatible character data and semisimplicity; equal characteristic polynomials of a single matrix do not distinguish its Jordan form. E.g. reordering diagonal blocks 2,3 gives conjugate matrices and same trace under every polynomial; a nontrivial Jordan extension at eigenvalue 2 is an explicit near-miss.

<a id="mechanism-87"></a>

## 87. Kill wrong weights on a stable quotient and glue all compatible functionals

**Source:** GLN, AnabelianGeometry/AbsoluteGrothendieckConjecture/AllJets/FiltrationInduction/WeightSeparation.lean, sum_mem_of_weights_ne, exists_glue_linear_forms, weightZeroProjector_apply_of_nat_weight.

**Construction and closing step:** Restrict T to stable S and descend modulo stable Z∩S. The desired generalized eigenvector and matching leading term have common weight k; their difference equals a sum of classes of weight μ_i≠k. Independence of generalized eigenspaces forces that entire sum zero in the quotient. For nested S_j, define one linear functional on their union by choosing any containing stage; use max(i,j) to prove well-definedness and linearity. If each functional vanishes on restriction kernel, the dual-annihilator identity lifts it through the restriction to one global functional. For bounded integral semisimple weights use P_n(T)=∏_{j=1}^n(1−T/j) to project exactly to weight zero.

**Transfer gate, cost and test:** Needs stable quotient, distinct eigenvalues, compatibility on overlaps and actual restriction-kernel annihilation. Over characteristic zero with weights 0,1,2, P₂=1−3T/2+T²/2 works. In characteristic 2 denominators fail; generalized nonzero eigenspaces may require repeated factors, not this simple projector.

<a id="mechanism-88"></a>

## 88. Construct a separating dual cochain for the exact missed boundary

**Source:** GLN, ArtinConjecture/AllFieldsProofs/EveryField/Automorphy/CohomologyComparison/ChainCochainPairing.lean, dualKillsP_pair, dualKillsP_sep, dualKills_holds.

**Construction and closing step:** Establish chain-cochain adjointness ⟨b,∂x⟩=⟨db,x⟩ directly on single-support chains and extend linearly. Show a map on coefficients moves to the dual map inside the pairing. Assume the image of a cycle x is not in the actual boundary space B. Quotient by B and choose a linear functional separating its nonzero class; pull back to an annihilator f of B. Its restriction to single-support chains is an actual cocycle by adjointness. The original cohomology-killing hypothesis makes its transformed cocycle a coboundary, so pairing with x vanishes by ∂x=0, contradicting f(image x)≠0.

**Transfer gate, cost and test:** Uses field coefficient dual separation, all relevant cocycles, and actual boundary maps; dual separation over a ring or restricted function space needs a new proof. For B=span e₁ in Q² and y=e₂, coordinate f₂ annihilates B and gives value 1, so detecting the missed boundary is constructive.

<a id="mechanism-90"></a>

## 90. Weighted determinant pivot certificate and prioritized annihilator complement

**Source:** GLN, ForMathlib/LinearAlgebra/Determinant/MaximalDeterminantBasis.lean, exists_basis_subfamily_weighted_repr_le, exists_basis_coord_mem_range, exists_basis_det_smul_eq_sum.

**Construction and closing step:** Choose subfamily maximizing |det|·∏ weights. Replacing column j by a_i changes determinant by its j-coordinate and weight product by w_i/w_j; maximality gives |c_ji|w_i≤w_j for every i,j. Dualize to select separating measurements, get Kronecker pivot coordinates. With trivial valuation and weights 2 for preferred forms ω and 1 for fallback η, all preferred readings on fallback basis vectors vanish (else 2≤1). Use the resulting block-triangular evaluation matrix with determinant 1 and integral replacement tests to derive Cramer identity with integral coefficients for a chosen invisible coordinate.

**Transfer gate, cost and test:** Existence by finite maximum does not by itself compute the maximizing basis; use explicit local swaps to achieve the same inequalities, with a proved potential budget and bit costs. With vectors (1,0),(0,1),(2,1), selecting (2,1),(0,1) yields determinant 2 and bounded coefficients; starting determinant 1 may violate them. For arbitrary weights, potentially long improving paths need an independent bound.

<a id="mechanism-92"></a>

## 92. Relative transcendence-rank chain rule from one actual independent set

**Source:** GLN, ZilberPink/Modular/AxSchanuel/Rank.lean, R1c_holds, R1e_holds.

**Construction and closing step:** Choose a transcendence basis I of B over C, and J of A over C(B). Algebraic independence in a field tower shows the disjoint union is independently generated over C. Show all B lie in closure I, then all A lie in algebraic closure of B∪J and hence I∪J. Thus rank(A∪B)=rank(B)+rank(A over C(B)). Equality of full joint polynomial relation kernels implies equality of pullback matroids on labels, so the same rank function transfers to a second representation at every subset, not just the entire set.

**Transfer gate, cost and test:** Requires joint relation equivalence for every polynomial, field and algebraicity hypotheses; equal marginal ranks alone cannot identify the matroid. In C(x,y), A={x+y}, B={x,y}, relative rank(A/C(B))=0 while marginal A rank=1; union rank is 2, not 3.

<a id="mechanism-93"></a>

## 93. Additive defect identity propagates equality and forces lifting

**Source:** ATC XI, proof of thm:selmer and cor:lifting (35569–35655); XII, proof of thm:order and end:lifting (27351–27402).

**Construction and closing step:** Use exact sequence 0→A→B→C→0, additive target m and left-exact measured h. If δ=m−h≥0 for all terms, exact dimensional accounting gives δ(B)=δ(A)+δ(C)+dim coker(h(B)→h(C)). Equality on total B forces equality on every subquotient and surjectivity of every connecting lift along a composition series. If equality known only on simples, the same identity decomposes the remaining deficit into actual cokernels; they vanish automatically only for split objects. This is the precise obstruction, so do not infer nonsplit lifting from mere equality on constituents.

**Transfer gate, cost and test:** Requires exactness at the first two terms and additive m, nonnegative δ throughout. Example m(A)=m(C)=1,m(B)=2; h(A)=h(C)=1 and h(B)=1 gives one missing lift despite both ends sharp.

<a id="mechanism-96"></a>

## 96. Recover one extra orthogonal direction after polynomial masking

**Source:** ATC XIII, positive:separation and proof of positive:line (22499–22714).

**Construction and closing step:** Under failure of splitting use connected Zariski closure, character/Burnside separation and Chebotarev to choose a common good p; the line lies in span S of other generalized eigenspaces. Choose a lattice basis of polynomial-dilation rows P(R(F))A_g in S and complement rows; adjugate gives fixed denominator exponent e and free upper digits of Ay after the bottom. Two matched tests ψ=Q(S_p)φ have identical displaced errors but polynomial PQ annihilates the rows in the first; P preserves the target row in the second. Add masks before comparing so both distributions uniform; isometric addition cancels common mask and recovers the hidden reading. Encode all rows, the moved Tate digit and two masks on one page in order: bottom digits, S digits, Tate digit, complement digits, masks, fiber index. Near-identity row changes are digitwise permutations conditioned on prior digits, preserving prefixes and paying at most fixed q₀^e error values. A single common prefix contraction gives r+3 orthogonal unit directions against calibrated ceiling r+2. Construct the retraction and only then untwist and trace coefficients down.

**Transfer gate, cost and test:** Requires common Frobenius tests, bounded-denominator rows, positivity/isometry, common prefix realization and calibrated rank cap. Distinct per-reading partitions without compatible prefix permutations cannot imply extra rank. A unitriangular digit map (a,b)↦(a,b+a mod p) preserves prefix a; swapping a,b generally does not.

<a id="mechanism-104"></a>

## 104. Preserve multiplicities by proving injectivity of the witness index before summation

**Source:** ATC XXIII, proof of intro:ascent (25853–25891), parity:obstruction (29576–29630).

**Construction and closing step:** Construct local lift matrices and same tuple matching in towers; fix connected central character downstairs. Prove elliptic index images pairwise distinct; sum nonnegative contributions only then, so each upstairs index charged at most once. Central extension with simply connected derived group preserves actions, multiplicity and weights, so transport to that group and restrict the resulting inequality back to original inputs. Finite output multiplicity bounds number of positive integer contributions. For the separate sharpness obstruction construct local switches before auxiliary witnesses: scalar products on all generators are set to 1 using reciprocity and one sign choice, then a switch toggles the product by −1, eliminating invariants for odd parity; separate parameter uniqueness prevents alternative labels repairing it.

**Transfer gate, cost and test:** Need actual injection of index sets (not just object labels), nonnegative contributions and preserved multiplicities; finite number follows if positive contributions have a common lower bound such as integer weight 1. Three distinct labels mapping to one shared upstairs index cannot each be charged as a distinct copy. Even parity restores the scalar test, but does not imply occurrence without the separate supply and uniqueness theorems.

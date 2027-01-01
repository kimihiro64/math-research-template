# Reconstruction, comparison, and geometric lifting

Read the [decision guide](proof-closure-mechanisms.md) first. These are source-traced mechanisms; apply their stated hypotheses and charge all costs in the receiving theorem. IDs are stable across the collection.

<a id="mechanism-18"></a>
## 18. Test extension splitting by morphisms, not constituent invariants

[Paper V, `models:test`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex).
For a filtered object $V$ with graded sum $S$, use the exact degeneration
sequence $0\to A\to A\oplus V\to S\to0$. Left exact Hom in source and
target yields $\dim\mathcal L(V,V)\le\dim\mathcal L(S,V)\le\dim\mathcal L(S,S)$.
Other charge terms are additive over filtrations, so the corresponding
conductor defect has opposite inequality. Equality forces the cokernels
of all restrictions $\mathcal L(S,V_i)\to\mathcal L(S,C_i)$ to vanish;
lift the actual projections onto each graded summand and restrict to split
each short exact sequence. Positive weights plus local nonnegative defects
make one global equality certify all local equalities. Use the correct Hom
category: inertia and monodromy together, not ordinary vector spaces. The
source distinguishes local splitting after Frobenius semisimplification
from actual splitting when additional hypotheses hold. Reuse when the
ordinary invariants cannot see extension classes; form the endomorphism
comparison and recover the missing morphisms by exactness rather than
assuming an isomorphism from equal dimensions alone.


<a id="mechanism-20"></a>
## 20. Exhaust infinitely many representations by an integral generator ring

[ATC VI, `companions:eigenvalue`, `companions:list`, `thm:companions`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex), proof around lines 73780-74020.

Over a local field k, for an absolutely irreducible module with traces in k, choose d² actual group matrices spanning the full matrix algebra over the algebraic closure. The trace Gram matrix recovers all multiplication coordinates over k. If a group matrix has a simple eigenvalue in k, use coprime polynomial factors to form its rank-one projector e over k. The left ideal Ae is the desired d-dimensional representation over k. Two Frobenius places of different residue characteristics ensure a usable simple eigenvalue at every new coefficient prime. To descend ALL tensor constituents of a list, compactify the weight grading, use the finite component group to obtain finitely many image groups on finite covers, and the finitely generated **integral** representation ring of each compact Lie group. Pay descent on its finite actual generators. Write each remaining simple as a virtual difference [A]-[D], with A,D actual models. Solve the linear intertwining equations over k; injectivity is a nonempty open condition over an infinite field, so D embeds in A over k, and the cokernel realizes the desired simple. Rational generation or mere equality of dimensions will not work. This method is powerful for unbounded family coverage, not automatically for computational complexity: count generator sizes, word lengths and matrix bit costs separately.


<a id="mechanism-26"></a>
## 26. Recover finite rank at all precisions, then kill unipotent errors by maximal degree

[ATC VI, `inverse:finite`, `inverse:newton`, `inverse:pairing`, proof of `thm:inverse-functions`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex), lines 69384-69553.

Start with compatible finite-precision functions whose translate modules have length at most kr modulo a uniformizer to power k. For b independent exact translates, choose b evaluation points giving an invertible matrix. If its elementary-divisor valuations are a_i, the column span mod uniformizer^k has length kb-sum(a_i) for k>max(a_i). It is an image of the finite-precision translate module, hence b≤r by letting k grow. This proves bounded exact rank without assuming a fixed quotient or intermediate basis. Compatibility must be proved for the functions themselves, not for arbitrary chosen quotients; here density and first traces give it.

Now the determinant power-trace identity of degree n+1 holds on the Zariski closure J of the translation action. Let U be the unipotent radical of its connected part and F(A) the matrix coefficient. Test polynomial paths A(t)=A product exp(t B_i), with B_i=log(u_i). All B_i are simultaneously strictly upper triangular; their products have bounded degree independently of word length. Choose a path maximizing the degree b of F(A(t)). Powers A(t)^j are paths of the same family (conjugated B_i, valid by normality), so F(A(t)^j) has degree≤b. In the degree-n+1 Newton identity the (n+1)-fold product F(A(t))^(n+1)/(n+1)! has degree (n+1)b; every other term has≤n factors and degree≤nb. Thus b=0. The whole U fixes all translates; it is trivial in the faithful action. Reductive complete reducibility plus finite-component averaging gives semisimplicity. Central forms on the resulting product of matrix algebras are weighted block traces, and exact Vandermonde equations with integer multiplicities force the weights rational. Positivity/integrality needs a separate argument (22); the four-group example in VI shows that cyclic power readings alone permit negative and fractional character coefficients. Reuse for an exact algebraization after bounded finite approximations or to rule out all nilpotent defects from one polynomial identity. The crucial closure is a family stable under taking powers, with a uniform degree cap.


<a id="mechanism-41"></a>
## 41. Close a nonlinear lift with one exact homotopy correction

[ATC IX, `flat:equivalence`, `higgs:equivalence`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IX/paper.tex), lines 3339-3422,4520-4595.

The differential graded algebra has a chosen homotopy h on degree two with dh=1 and image h(u) annihilated on BOTH sides by positive-degree cochains. Every degree-one matrix alpha splits uniquely as a+h(u), da=0, u=d alpha. Since alpha²=a², the Maurer–Cartan equation d alpha+alpha²=0 is exactly u=-a². Thus alpha=a-h(a²) gives all flat lifts with inverse a=(1-hd)alpha; one quadratic correction suffices, not an uncontrolled recursive series. The source constructs h at infinity (local degrees sum to field degree) so finite residues are unchanged. Intertwiner fa=a'f also intertwines the corrections; degree-one insertions in different tensor factors anticommute, so tensor square has no cross term, and negative transpose handles duals. Strict weight lowering yields nilpotence and associated grades. Reuse when a proposed object is closed only modulo an obstruction: find actual contracting primitive whose image lies in a square-zero annihilator ideal; compute exact lift and inverse; if the image does not annihilate other terms, higher corrections are required and one step is invalid.


<a id="mechanism-42"></a>
## 42. Eliminate nonprimitive defects in increasing filtration drop; compare local quotient costs

[ATC IX, `monodromy:splitting`, `orders:mixed`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IX/paper.tex), lines 3755-3865,4664-4831.

For filtered WD pair with identified pure grades, on weight-drop d>0 Hom space Y_d prove exact direct decomposition Y_d[nu]=[N_0,Y_d[1]] ⊕ (Y_d[nu]∩ker ad N_0^-). Injectivity of raising on Y_d[1] follows from pure string modulus <1 at top; primitive complement only appears for d≥2. First split Weil action: centralize finite inertia with power of Frobenius; hypothetical nontrivial unipotent log has smallest lower component commuting with N_0 contrary to injectivity. Now conjugate by 1+b_d at increasing d. This adds [N_0,b_d] to d-component and changes no smaller drops. Unique b_d kills its nonprimitive part. Any filtered morphism has no lower term by same first-component test, giving naturality and tensor compatibility. Actual variable-size elimination runs once per drop; representing/proving the complement is the hard step.

For mixed extension of unit by M, use actual graded column b modulo gauge image a y with y one global invariant vector. Local allowed quotients Q_v=coker(N_v: V[1]→V[nu]); primitive parts surject Q_v by eliminating highest weight and descending. Independent finite entries can be prescribed, proving relaxation exact sequence when adding places. Enlarge marking S' to contain all mixed support; there the allowed columns = Z_S'(V), giving exact sequence Hom→V^invariant→Z→Ext and pure order identity. Restore each omitted place: subtract dim Q_v on BOTH extension side and Tate-dual Euler pole side via transpose of N_v. This is a clean support correction ledger, not merely counting graded ranks. Two local splittings can require different gauges; the source example b=(1,0) modulo common gauge (1,1) is locally split everywhere yet globally nonsplit. Do not conflate unfiltered local splitting with one global filtered lift.



<a id="mechanism-43"></a>
## 43. Turn labeled finite comparisons into a single global comparison; test sections on whole cosets

[ATC X, `global:connected`, `thm:global`, `thm:splitting`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/X/paper.tex), lines 602-725,1413-1475,1662-1715.

For compact groups with profinite component quotient, every simple of the identity component occurs in an ambient representation by Peter–Weyl; after passing to finite field subgroup whose image equals the identity component in the joint Lie image, it exists on its own space. Intertwiners descend by the same joint finite-image equality. Thus the direct limit of positive representation semirings equals the semiring of the component. Match finite lists of representations; the tensor words and duals generate ALL simples of their faithful joint images by density of matrix coefficients. Reconstruction for connected reductive Zariski closures identifies those groups via semiring, and conjugacy of maximal compacts gives the actual compact isomorphism. For each finite list the compatible candidate isomorphisms form a compact conjugacy orbit. Restriction to sublists is well-defined since kernels match; any finite collection of compatibility constraints holds by starting from union-list. Compactness yields one global isomorphism of inverse limits. Uniqueness up to ONE conjugator follows by the same finite intersection property in the compact derived kernel. This strategy requires full operations/positivity and actual conjugacy-control, not arbitrary abstract character equality.

To prove no section reproduces almost all marked returns, take one two-dimensional representation on which the kernel surjects SU(2). On each kernel coset the given section trace is fixed, but the actual trace is Haar SU(2) times a phase, with density≤1/pi. Thus agreement to epsilon has conditional probability≤2epsilon/pi uniformly in every coset and in an allowed time-torus parameter. Equidistribution against continuous majorants, then epsilon→0, gives density zero. This is a test of the entire joint fiber, not a marginal sampling argument.


<a id="mechanism-46"></a>
## 46. Lift a compatible diagram before truncation, keeping two witnesses in one kernel

[ATC XII, `detection:lift`, `detection:lower`, `detection:exhaustion`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XII/paper.tex), lines 26929-27075,27301-27405.

The common horizontal solution has vertex classes and edge agreements modulo global sections. Truncating each representative first can lose last bands under endpoint twist increase. On full analytic quotients where each increase ell_i is invertible, take one reduced-twist Laurent lift v_i for every vertex; each edge takes one lift w_f at BOTH lowered twists. Then u_f,i=R_i v_i-ell_j w_f and u_f,j=R_j v_j-ell_i w_f are global at singly lowered twists; exact equation R_i ell_i v_i-R_j ell_j v_j=ell_i u_f,i-ell_j u_f,j. Choose allowances by ascending face dimension and only THEN depth large enough to detect all global sections. Define full band map tau. Kernel of the desired quotient represented as an actual closed Banach kernel (xi,a,beta) with equations tau xi-b a-i beta=0 and Delta i beta=0; retain both witnesses rather than separately quotienting. Joint monicity [b,i] and rank-category exactness identify its projection with kernel of quotient map. Subtract actual a sections from full Laurent representatives; beta controls regular infinity bands, zero finite puncture data, and high-section detection upgrades zero truncated edges to full equality. The paper then applies scalar-frame regularity and detection to force joint vanishing. Rank comparison gives m≤h; earlier opposite bound forces equality and zero-rank cokernels, hence isomorphisms in the rank localization. The paper explicitly does NOT assign a Galois class to each harmonic form: rank isomorphisms at two positions are not an actual joint realization map between them. Reuse for a gluing/extension problem only if invertibility, lift bounds, full-term detection and passage of kernels are paid.



<a id="mechanism-47"></a>
## 47. Recover a geometric point by transporting a stabilized subgroup into a valuation

[GLN, AnabelianGeometry/SectionConjecture/FundamentalGroups/SectionFixesOnePlace.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AnabelianGeometry/SectionConjecture/FundamentalGroups/SectionFixesOnePlace.lean), `BEnd.eq_top`, `BEnd.fixes`, `end_holds` (under explicit hypotheses supplied in SectionConjecture/Statement/Composition.lean).

The section first extends to an abstract group represented by a marked curve Y via actual local-to-global reciprocity and local realizations. Mochizuki Hom theorem yields a field homomorphism intertwining the global group actions. Select a valuation c at a marked place whose geometric stabilizer is normalized by the section. Under the cusp-detection theorem the geometric stabilizer determines the actual valuation; conjugating by a section element preserves it. Pull c back through the field homomorphism to obtain a stable valuation on the original curve. Nontriviality is not automatic: if the pullback were the entire source field then the target valuation contains that field, and transcendence degree≤1 plus a transcendental element in the source make target algebraic over it. Integral closedness of valuation ring now implies the target valuation was trivial, contradiction. The local p-adic uniqueness theorem applied at one actual finite place gives uniqueness. Reuse a stabilizer-based construction only if recovery of the object from its stabilizer is paid and pullback nontriviality is proved. Here the critical ingredient is not a generic group-to-geometry slogan: it is a concrete group transport, valuation recovery theorem, transcendence-degree obstruction, and local uniqueness at the correct input.


<a id="mechanism-49"></a>
## 49. Encode all varying least supports as one universal extension; evaluate to recover each support

[ATC XVI.A, proof of `thm:minimum`, `minimum:common`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.A/paper.tex), lines 5110-5215; [ATC XVI.C, proof of `overlap:classes`, `payoff:surface`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.C/paper.tex), lines 2901-3045.

If F_r is a finite-dimensional space of extension classes of degree≤r and U_F its least support, the source's weight lower bound requires degree≥d_F-1 for lowest weight -d_F. Attainment uses a lifted extension space in U_F and a common realization surjecting onto this support in degree d_F-1. To realize ALL individual minima without separately constructing each U_e, form the universal class xi_r in E(V⊗F_r^dual)=Hom(F_r,E(V)) corresponding to inclusion. Its least support D_r lies inside U_F⊗F_r^dual. Evaluation v_e at e gives v_e(D_r)=U_e by naturality of least support. Use only one list of two entries per degree (space lift and universal class lift) in the common realization. Project to D_r and evaluate; a single cycle realizes all classes with a linear family of maps whose image is exactly the individual least support. No enumeration of the infinite support family. Critical prerequisite is a genuine natural least-support theorem and an actual common surjecting carrier, not formal scalar evaluation alone.

In the special elliptic product case XVI.C, another global coverage mechanism builds rational chains for a basis of each local detector space Z_p with exactly one nonzero detector, and an independent real class if needed. Any finite relation is tested at an auxiliary coefficient prime not in the finite set B; local readings force each coefficient zero, real Hodge reading kills the last. One-prime tensor density preserves independence after scalar extension, and known dimension equals number of these classes, so they span every finite-ramification extension space. Union over B covers all; faithful scalar extension descends surjectivity. Project into BOTH odd Kunneth factors on the same surface, preserving equality before projection by inclusion j and retraction p with p j=1. The source's construction of the prescribed chains is a substantive prerequisite, not implied by the dimension count. Generalize this pattern when detectors can be isolated and finite subspaces have exact cardinality: choose globally consistent basis witnesses, prove separation at a common auxiliary position, and use known dimension to force coverage.

<a id="mechanism-50"></a>
## 50. Use the joint path coefficient space, not the individual arrows, to recover all diagrams

[ATC XVI.D, `paths:recovery`, `paths:descent`, proof of `payoff:finite`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.D/paper.tex), lines 2771-2885,3111-3150.

For a weight-decreasing quiver, record for each input m and output functional lambda one vector c_(lambda,m)=sum_(paths p:s→z) lambda(X_p m) p, with X_p composed in traversal order. Empty paths are identity. Define coalgebra by cutting each path at every vertex; coassociativity is exact enumeration of two successive cuts, and the coaction on m is sum_p p⊗X_p m. Its subobjects ARE the quiver subobjects. The coefficient-space criterion for comodules says M occurs as subquotient of finite sums of candidate sources iff C(M)⊂sum C(D_i). Scalar extension commutes with spans and inclusion descends faithfully. For recovery of an entire finite family, construct rational systems spanning the maximal-length path coefficients while having no longer paths; subtract shorter-path parts using already paid span induction. Restrict to finite named arrows and intersect rational spaces, choose a basis of this intersection, take direct sum of their actual sources. This one rational source works uniformly after scalar extension. Example: three vertices with a:s→t,b:t→z,c:s→z and scalar action all one force relation X_c=X_b X_a in every subquotient; cannot generate diagram with a=b=1 and c=0 even though all grades and adjacent extensions coincide. Recording path coefficients rather than marginal arrows distinguishes them. This is suited to simultaneous multistep reconstruction; number of paths can grow exponentially even with weight decrease, so a polynomial algorithm needs a succinct basis representation or structural closure theorem.


<a id="mechanism-51"></a>
## 51. Realize a natural inverse as one completed dual-basis kernel, with exact multiplicity and degree corrections

[ATC XIV, `normalized:regulator`, `normalized:tower`, `inverse:class`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex), lines 791-900,1214-1305.

The source has an actual common column comparison y_R and normalized positive eigenspace i of a harmonic operator; define the regulator for a class x by the unique inverse image of x⊗e_+ in that eigenspace. The cup identity comes from plugging these same columns into the scalar comparison, not choosing bases by dimension. To realize the inverse simultaneously on all types, distinguish horizontal harmonic degree and vertical arithmetic cocycle degree. Form a completed (1,1) class from dual bases of each type rho: sum_rho dim(rho) sum_j <alpha_j cup R_rho^-1 z_j>. For test z in simple eta, integration of z cup alpha gives an actual invariant map rho→eta. Schur kills unlike types, while for rho=eta the map is its trace p_F(z,alpha) divided by dim(rho) times identity. The explicit dimension factor cancels this and the dual basis reconstructs the original vertical class. The same argument proves uniqueness and basis independence, and only finitely many compatible components contribute to each coefficient. On a field cover, restriction and sheet evaluation commute BEFORE degree, but degree multiplies by relative field degree. Thus the inverse KERNEL class must be divided by [L:F] whereas vector maps already account for the sheet isomorphisms. This extracts an actual natural inverse operator using common dual pairing rather than rank equality or a separately selected map for each input. Requires perfect pairing, actual class/vector comparison and finite per-input support. Multiplicity or normalization mistakes propagate to all types, so test on a single nontrivial-dimensional type and a cover.

<a id="mechanism-52"></a>
## 52. Measure the exact detecting rank of a hidden higher interaction

[ATC XIII, `equiv:choices`, `choice:rank`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.tex), lines 39331-39530.

On a completed free negatively graded Lie radical, first extensions test precisely abelianization. Automorphisms fixing those tests and finite operators can still substitute a generator z by z+b(zbar), with b in closed bracket ideal and vanishing on the local generator subspace. The inverse is a finite geometric operator series modulo each bracket-length quotient. The source actually constructs weight-compatible generator lines x,z_q,z (finite residues at distinct primes and an infinity-only generator whose projection kills every finite monodromy correction). Replace z by z+(ad x)^(m-1) sum_q t_q z_q. All objects with ≤m nonzero weight grades kill products of m lowering maps, and all tensor constructions from them retain the same action. But on one explicit m+1 grade chain, z_q is the first arrow and x the remaining arrows, other maps zero. Exactly x^(m-1)z_q survives, changing zero z action into a nonzero terminal map for t_q≠0. No conjugacy can undo it. This proves the sharp first detecting rank. Reuse to design stronger probes or prove impossibility of low-order certificate inference: identify the filtration/order in which an alleged ambiguity first appears, then construct an admissible minimal chain actually detecting that coefficient, rather than assuming matching low-degree tests implies global uniqueness. The freeness and existence of the infinity-only generator are specific source prerequisites.

<a id="mechanism-53"></a>
## 53. Recover integral data from finite character tests, eliminating the invisible subgroup before precision descent

[ATC XV, `end:finite`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex), lines 5348-5442.

To compare two absolute orientations at quotient D modulo p^a, represent change by a unit. First pass to a joint quotient D_0 for D and the twist at required modulus, then a higher D' whose SK_1 map to D_0 is zero; this is the independent existence prerequisite. Test split irreducible character determinants on D' at precision b=v_p(|D'|)+max(a,s_p), s_2=2 and s_p=1 otherwise. The integral logarithm reconstruction divides by |D'|; the paid extra precision leaves c in p^max(a,s_p), so exp(c) is congruent to 1 mod p^a and has the same determinants as the changed unit. The remaining unit lies in the invisible kernel that dies on D_0. Undo the twist only on D_0 mod p^a and project to D. Arbitrary coefficient twists add a finite character untwisting step, costing v_p(|C|) extra digits for the image C at that precision. Equality of all finite reductions then gives equality of the adic basis, even if a different realizing orientation is used at each precision (uniqueness of reductions supplies compatibility). This is an exact arithmetic repair for marginal character agreement: identify invisible kernel, kill it by a controlled enlargement, pay denominator/log radius, and reduce. Counterexample C_2 at p=2 has determinants ±1 congruent mod 2 but distinct units in F_2[C_2]. Do not confuse finite determinacy with bounded computational cost: group size and the killing quotient must be independently bounded.

<a id="mechanism-54"></a>
## 54. Retain a local primitive as a second coordinate to recover finite precision classes

[ATC XVI, `reconstruction:precision`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI/paper.tex), lines 18535-18656.

For a cocycle c with coefficients in D[q] in divisible group D, choose local primitive u with c|_r=du in D. Let B be framed cocycle classes y=[(c,u)], A local invariants, delta:A→B the trivial cocycle with frame. Retain t=qu∈A, not just the unframed class. Then qy=delta t and F_q(delta)={(y,t): qy=delta t}/{(delta b,qb)}. Conversely represent y by (c,u); relation gives (qc,qu-t)=(dv,v). Divide v by q in D, w with qw=v, and replace (c,u) by (c-dw,u-w), obtaining qc=0 exactly. The same argument on zero class proves injectivity. Reduction from pq maps (y,t)↦(py,t); inclusion maps (y,t)↦(y,pt), not the same map. Equivalent to tensoring the two-term complex [A→B] with the free resolution [Z→Z] of Z/q, thus retains the exact connecting map and distinguishes the two lost types. Local trivialization at precision q holds iff t∈qA. Reuse when taking torsion or a tower limit destroys classes: carry the frame and its multiplication obstruction through one joint quotient, prove inverse via explicit divisibility correction, and track transition maps before limits. This finite-level result is not by itself a geometric support theorem: existence of the actual framed representatives and the relevant local conditions must be constructed.

<a id="mechanism-56"></a>
## 56. Count mandatory valuation drops across a family of distinct precision layers

[ATC XV.A, `branch:finite`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.tex), lines 58872-58955 and following.

Represent orientation ratios for a fixed finite-image input by one unit power series H_0(X) over a fixed ramification index e, evaluating at q^n zeta−1. On layer j a primitive p^j-th root gives argument valuation s_j=1/phi(p^j), regardless of chosen n, since q^n−1 is smaller in absolute value. For two series P=H_0−H'_0, if the minimum of v_p(c_i)+i s_j is below b, agreement at that point mod p^b forces at least two minimizers. First-to-last minimizing indices give positive drop of coefficient valuations lying in e^-1 Z ∩ phi(p^j)^-1 Z, hence at least 1/gcd(e,phi(p^j)). For distinct slopes these index intervals have disjoint interiors and valuation drops telescope; initial valuation <b and all valuations nonnegative. Thus sum of required drops≥b is impossible. That proves every lower argument (larger valuation) agrees modulo p^b after enough layers, regardless of chosen sample within each. Sharpness: 1+product_j Phi_{p^j}(q^-n_j Y) agrees at all b−1 selected layers but differs by exactly b−1 digits at Y=1. Critical input: fixed coefficient field, single power series and distinct valuations; arbitrary independent interpolants have no common Newton-polygon budget. Reuse for quantitative precision/degree bounds by forcing ties in distinct tropical minima and charging disjoint valuation drops.

<a id="mechanism-57"></a>
## 57. Construct the integral lift before using split scalar evaluations to identify it

[ATC XV.B, `mixed:orders`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.B/paper.tex), lines 34883-35012.

Over a splitting field, every actual column carries its frame a_P and signed vector z_C=eta_P a_P. Under isomorphism of columns both transport together; conjugating the embedding permutes readings, so uniqueness gives Galois descent of eta to the center of the original algebra. But knowing the rational center readings does not imply integral descent. First evaluate the common integral orientation on the original projective-order lattices and compact cohomology complexes, take graded determinant products of the contractions there. To compare at lambda|p, take the order-span of a full lattice in the column: it remains free over the target integer ring; tensoring right projectives with this lattice gives projectives regardless of left-projectivity. Thus integral coefficient change identifies the actual constructed contraction with the desired column scalar. Reduced norm is bijective on the rational semisimple algebra, which identifies the rational arrow from the complete column table. The integral lift was already constructed before split testing, so no false injectivity of integral K_1 into rational K_1 is needed. Reuse when a joint integral object is determined by scalar invariants only after inverting denominators: solve the integral construction first, then use a faithful rational invariant to certify the image, rather than treating rational scalar compatibility as sufficient for integral gluing.

<a id="mechanism-59"></a>
## 59. Construct an algebraic projection by detecting the whole complementary kernel

[GLN, Results/AllFields/ProperCorrespondences/Motive.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/AllFields/ProperCorrespondences/Motive.lean), `projectorAlg`, `UAlg`, `step'`, `reach`, `exists_good`.

Given b:E→H, b':H→E with b'b=1, build algebraic operator u on H such that u b=0, b'u=0, and ker b'∩ker u=0. Decomposition H=im b⊕ker b' then makes u zero on first summand and invertible on the second. The Drazin inverse V is an algebraic family by the source's Drazin closure hypothesis. Consequently b b'=1−Vu, exactly, simultaneously in every realization. To produce u along a blowup, the source adds actual exceptional-divisor push-pull operators with powers of the normal action and lower-dimensional projection/pushforward, and applies the blowup formula to establish all three conditions. The algebraic family of u is obtained by induction on dimension for both centers and exceptional divisors, not by assuming arbitrary projectors algebraic. Then transport the constructed projector through the composite modification using functorial exact push-pull, and induct along the finite blowup tower; outer strong induction on dimension gives a good chart for every smooth proper input under the paid tower, blowup, algebra and trace hypotheses. Concrete transfer: when a known embedding has retraction but the projector is not visibly in the allowed operator algebra, construct an operator detecting EXACTLY the complementary kernel and use a polynomial/Drazin inverse inside that algebra. Do not claim Drazin closure over multiple fields without a common annihilating polynomial or compatible algebra argument. This is not a proof of the Hodge conjecture, which would require algebraicity of different marked subspaces.

<a id="mechanism-60"></a>
## 60. Upgrade a Frobenius sandwich to exact equality on finite-dimensional invariants

[GLN, Results/Clauses/PadicHodgeTheory/PeriodRingComparison/InvariantsAgree.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/PadicHodgeTheory/PeriodRingComparison/InvariantsAgree.lean), `frobSt_injective`, `exists_frob_eq`, `sameInvariants`.

Embed both coefficient realizations into the same de Rham ring, tensor over the coefficient field and prove injectivity/commutation of the induced map by checking every actual coordinate (the source uses tensor induction and coordinate separation). The sandwich maps don't give direct mutual containment: Frobenius of each image lies in the other side, with commuting action. On the Gauss side Frobenius is injective: clear denominators, compare coefficients of the polynomial after Frobenius scaling by invertible prime powers, and use crystalline Frobenius injectivity. The invariant subspace is finite-dimensional because it injects into finite de Rham invariants; hence this injective endomorphism is surjective. Given invariant y, backsolve y=Frob y', use sandwich alpha on y', then reflect invariance across the injective common map by equivariance. Reverse containment via the paid semistable isocrystal Frobenius surjectivity and beta. The same coordinate argument equates Frobenius and the signed derivative on the common image, not merely dimensions. Reuse when two realizations become comparable only after a regularizing operator: prove surjectivity on the ACTUAL invariant subspace, then backsolve and use injective reflection. Without finite dimension or independently paid surjectivity the unilateral sandwich may be strict.

<a id="mechanism-62"></a>
## 62. Recover a geometric carrier by checking all conjugate labels before descent

[ATC XVII, proof of `intro:tate`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVII/paper.tex), lines 3218-3304.

An abelian-type simple V with weights in {0,1} and not pure-zero/two has arithmetic weight one. It occurs in a semisimple tensor word on homology and its dual with a−b=1, since common good Frobenius weight is additive. After a finite field enlargement the Betti tensor group equals the monodromy group in shared coordinates (source comparison hypothesis). Choose a rational simple summand Y in the Betti word containing a local constituent W after scalar extension. The absolutely simple types of Y lie in ONE Galois orbit, since any orbit-sum of isotypic spaces descends to a rational submodule. Check the Hodge cocharacter on every conjugate type by transporting the embedding, using all labeled Hodge–Tate weights of W. This forces only two Hodge types on the ENTIRE rational Y, so the source's specialization lemma on polarized split summands produces an abelian variety B over a finite extension. Frobenius reciprocity plus Weil restriction puts V into Tate module of Res B over original F; choose a nonzero projection to an F-simple isogeny factor and semisimplicity splits it. Uniqueness up to isogeny follows from a nonzero intertwiner, descent of solutions to linear equations, Faltings. Reuse to descend a local arithmetic object when rational closure may add conjugates: choose complete orbit, verify every labeled geometric condition, construct carrier for rational group then induce/restrict and split to original object. The abelian-type and monodromy/specialization prerequisites are substantial.

<a id="mechanism-63"></a>
## 63. Compose transforms on the same intermediate object and use a separating observation theorem

[ATC XIX, `theta:compose`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIX/paper.tex), lines 32771-32849.

For two theta lifts, do not independently identify output classes. Keep the actual function T_x phi(a,·) in the intermediate group H, and apply the second lift to that same function. Its Whittaker observation is the double integral of the two compatible kernels and original input. Matching characters and the same observation formula on H give exact replacement by the first kernel, then the proved product/convolution law gives the composite kernel. Justify Fubini by outer Schwartz test absorbing polynomial growth of relevant inner seminorms on common supports. Both output forms are weakly outgoing, so their equality of ALL detecting Whittaker observations proves equality by detection theorem. The kernel version later needs different one-place uniqueness because the kernels need not be center-finite; a nonzero smooth compact norm-supported kernel is not annihilated by a polynomial in derivative. This is a transferable technique for functorial composition: keep intermediate object and compatible observations, prove integrals/joins commute under uniform cost, and use a separating family with the correct domain. Agreement on observations alone does not prove equality beyond the detection theorem's hypotheses.

<a id="mechanism-66"></a>
## 66. Localize a nonzero pairing to an exact point-mass unit

[ATC XXV, `reconstruct:unit`, `reconstruct:ordinary-adjoint` completion](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXV/paper.tex), lines 133040-133166.

For inverse measure-algebra Morita bimodules, choose m_0,n_0 with product detected by one compact-open test. Decompose both into clopen box pieces using coefficient projection idempotents; on finer partitions at least one pair retains absolute evaluation ≥original by ultrametric inequality, not a shrinking average. All pieces lie within fixed weakly compact bounds, common to both coordinate systems. Pass to a subnet with convergent pieces and centers; joint weak continuity of product preserves nonzero value. Coordinate minus center times indicator tends uniformly to zero, so each limit is simultaneous eigenvector for the coordinate operators. These yield linear Lie intertwining maps F,F'. Any nonzero measure mu with mu X=H(X)mu is supported where Ad(g)=H, by unique first-order coefficients of distributions and invertibility of a nonzero coordinate on a small open. Faithful adjoint action leaves at most one point, hence the measure is a scaled point mass, a UNIT. Normalize mn to 1; nm nonzero idempotent with same intertwining property is also unit, hence 1. Then m delta_g n is again scaled point mass, giving actual group map and character, both continuous by evaluation on compact opens. Taking Zariski closures of adjoint images yields algebraic comparison. Reuse when an abstract equivalence is available but an exact transport map is not: partition by common joint coordinates, retain nonzero pairing uniformly, use tight continuity to attain one atom, then force invertibility by a faithful support-separating equation. Compactness and faithful adjoint action are essential; ordinary Archimedean triangle inequality loses the uniform amplitude.

<a id="mechanism-72"></a>

## 72. Joint constructive parameter order with divisibility and padding

**Source:** GLN, GaussianModel/FormsAsCovers/MainTheorem/MainTheorem/PlacesAndLift.lean, lifted.

**Construction and closing step:** Fix the reserves and required site counts before choosing k, β, α in that order; ensure the entire row count fits the lift budget. Choose x from the drift bound, then a large t so the normalized offset is at most x/2. Obtain two offer-driven polytopes with the same previous parameters; eventual_exists and often allow arbitrarily large divisible q₂. Enforce all finite divisibility constraints by one common product, lift all placements jointly, then pad through the common frame. The final Placing preserves every prescribed earlier term and its term estimates.

**Transfer gate and cost:** Need explicit inequalities for each parameter, actual cofinality in the required congruence classes, and padding maps preserving all terms. For computational use, charge bit length of the common denominator and size of the padded object; cofinality alone is not a polynomial construction.

<a id="mechanism-74"></a>

## 74. Compute the obstruction cocycle from actual intertwiners, then split it

**Source:** GLN, Results/Clauses/AutomorphicForms/TwistedDescent/CliffordObstruction.lean, Clifford.core; CocycleSplitting.lean, s_split; GeneralCase.lean, descent.

**Construction and closing step:** Choose a normalized coset section s and intertwiners u. Define R(g)=f(g s(qg)⁻¹)u(qg). Both left and right covariance under ker q hold. The defect R(g)R(h)R(gh)⁻¹ commutes with the kernel representation; the assumed centralizer description makes it a unique central scalar e(c(qg,qh)). Associativity proves the cocycle equation, not just approximate compatibility. Realize the normalized cocycle as a compact central extension; t_tate gives a character whose restriction to the central circle is identity. Its associated cochain b trivializes the exact cocycle. Multiply by the correction before descent; nonunitary inputs are first normalized by an invertible twist and restored at the end.

**Transfer gate, cost and test:** Need normal kernel, irreducibility/centralizer and continuity, plus the special central-extension splitting theorem with its derived-kernel hypotheses. Not every cocycle splits: anticommuting involution lifts of C₂×C₂ may have a nontrivial projective class. For a coboundary c(x,y)=b(x)b(y)/b(xy), explicitly check all triples and rescale R by b⁻¹.

<a id="mechanism-76"></a>

## 76. Build a common graded witness from a split scene and transport joint moments

**Source:** GLN, GaussianModel/RationalPoints/Construction/Main.lean, hasSource_of_link, hasSource_of_scene, theorem12_4; GaussianModel/RationalPoints/Isotropic/Main.lean, zerosArePoints_of.

**Construction and closing step:** The given minimal spectral zero supplies a staged link. Choose a split scene with generality, flat sheaves on the scene and its split, and compatibility of Chern readings. Construct the graded extension via link.exists_graded once for both readings, using neutral summands and testability; realize the three linked stages as one Stages.Triple. Its mean and spreading theorems construct a source with exact mean 2D and scaled spread D/‖e‖². The outer theorem uses minimality and [growth] to get D>0. Transport to a closed complex curve with a common flat power and all scalar structures, and recover actual classes via exists_classes; multiplicities are first shown integer for every χ,t using order results.

**Transfer gate, cost and test:** This is not a general zero-to-point theorem for arbitrary operators; it consumes the special Gaussian mixing bounds, exact swaps, flat sheaves, moment/testability and growth assumptions. Two separate distributions with the same means can have different cross-moments (X=Y vs X=−Y with ±1), so preserve the joint staged link.

<a id="mechanism-81"></a>

## 81. Use one fixed cyclic vector to construct a field of definition

**Source:** GLN, Results/AllFields/Rationality/SemilinearDescent.lean, definedOver_of_fixed.

**Construction and closing step:** Choose y≠0 fixed by every available semilinear intertwiner. Irreducibility forces span of orbit ρ(g)y to be the full module. Extract a basis from that one orbit, so every semilinear intertwiner fixes each basis element. For all matrix entries, expansion in the common basis shows applying the intertwiner is exactly applying γ coefficientwise; commutation with ρ then makes every entry γ-fixed. Fixed-field characterization places the entries in E. This constructs an actual E-model in a single basis, without choosing compatible cocycles for all γ.

**Transfer gate, cost and test:** Need a jointly fixed cyclic vector, actual semilinear commuting maps and fixed-field characterization; projective fixed line alone requires normalization, reducible representations need a spanning set. If y generates only a proper invariant line, orbit coordinates cannot cover the rest.

<a id="mechanism-83"></a>

## 83. Use exact sequence multiplicativity and descend a marked constituent

**Source:** GLN, Results/AllFields/ProperMotives/SubquotientCharpoly.lean, det_exact, charpoly_exact, trans; TwistsAndSubquotients.lean, matches_add, le_of_isSubquotient, exists_constituent.

**Construction and closing step:** Given an actual invariant subspace and quotient, restriction/comap and quotient equivalence make determinant multiplicative even without equivariant splitting. Apply to tI−M to obtain charpoly factorization. For nested subquotients construct W∩q⁻¹(U) and composite map, with exact surjectivity and invariance. Match actual complementary representations to global constituents, then uniqueness of isobaric forms forces submultiset containment. Induct on original dimension: if reducible, actual complementary smaller-rank sub/quotient models account for all constituents, so select the one carrying the marked label and descend until irreducible.

**Transfer gate, cost and test:** Need actual invariant spaces and automorphic matching/uniqueness for each complement; a factor in an arbitrary polynomial is not an algebraic subobject. Matrix [[2,1],[0,3]] restricted to span e₁ and quotient has determinant product without a chosen invariant splitting. A noninvariant proposed line cannot support the construction.

<a id="mechanism-86"></a>

## 86. Generate a modification chart by ratios and retain all common function-field coordinates

**Source:** GLN, AlgebraicGeometry/BlowUps/RatioCharts.lean, gens, top, chart, pull.

**Construction and closing step:** Given ideal generators s_l and nonzero a, construct q_l=s_l/a in the actual blowup algebra. Show every ideal generator j/a belongs to the algebra generated by the q_l and base ring by span induction, then every adjoined element by algebra induction. If successive rings have generator families t,q containing 1, demonstrate the image quotient is generated by pairwise products f(t_i)q_j using surjectivity and closure induction: 1 makes each family recoverable. The chart isomorphism is compatible with restriction, and the generic-point stalk map identifies every chart reading in the same function field.

**Transfer gate, cost and test:** Need a nonzero divisor (domain/nonzero hypothesis), actual chart injection and quotient surjectivity. Example blowup of (x,y) has chart A[y/x], with x·(y/x)=y; pair-products recover both families only if both include unit or a substitute. Dividing by a nilpotent/nonunit without localization is not legitimate.

<a id="mechanism-94"></a>

## 94. Take one finite support for all rational extension classes, then trace it down

**Source:** ATC XVI, conclusion:open, proof 18708–18786, plus thm:support proof 14467–14520.

**Construction and closing step:** Use actual localization and purity 0→V→V_U→C_Z→0, where C_Z is kernel of cycle-class map from permutation space of codimension-m components. Invariants are orbit sums, and relations on their Betti classes are rational, so connecting classes are precisely supported rational Abel–Jacobi classes. Fix one finite Galois extension L and select a finite basis of W_L; union the support and all conjugates, descend to K. For each intermediate E, res then cor multiplies by [L:E], invertible over Q_p, so traces of the selected cycles span W_E on the same open. To realize also split extensions add two distinct properly meeting rationally equivalent hyperplane sections: their nonzero difference residue has zero connecting class. Pull back along the chosen nonzero invariant residue and use injective pushout to embed the entire marked extension, not just its class.

**Transfer gate, cost and test:** Requires each selected class already geometric, finite-dimensional W_L, purity and rational coefficients; does not prove arbitrary cohomology classes algebraic, nor uniform integral descent at primes dividing [L:E]. A split extension needs a nonzero residue even when class zero.

<a id="mechanism-95"></a>

## 95. Filter costly cofibers by index growth and exhaust from the highest occupied grade

**Source:** ATC XVI, moving:bound, moving:exact (7976–8030); comparison:two (13308–13355).

**Construction and closing step:** Make a polynomial change of the cooperation generators, kill ordinary variables successively using multiplication injective on the monomial basis (cofiber basis is the complement). Filter by remaining special indices p^h−1 and at most one zero index for the coefficient q. At depth j the weight u is at least the sum of distinct first j−1 special indices (j for integral coefficients), so u+j>k forces all higher graded terms to vanish in the negative range. Lift to last allowed J, kill each graded image with cobordism moving, and descend one step. Each enlargement is ≤max{N₀+1,k−j+2}, giving final stage max{N+J+1,k+2}, independent of coefficient order; for finite q kill the boundary first and then integral lift. At cofiber endpoint truncate before comparison so an unpaid next-degree kernel does not enter.

**Transfer gate, cost and test:** Needs the actual monomial/free cofiber construction, negative-range vanishing and uniform moving on every graded image. For p=2 the sums of distinct indices 1,3,7 grow faster than linear; multiplying by arbitrary precision q does not add further positive indices. If the truncation destroys a needed higher-degree arrow, the bound does not recover it.

<a id="mechanism-99"></a>

## 99. Patch local free frames by idempotents until the generated ideal detects everything

**Source:** GLN, Results/Clauses/PadicHodgeTheory/PeriodRingComparison/PeriodFrame.lean, IsFree.frob, exists_injective, isSemistable, nonempty_frame.

**Construction and closing step:** Start with an idempotent η where the invariant frame is free. Frobenius gives further idempotent patches and transports freeness by lifting fixed vectors under Frobenius. Inductively merge Z_new=η_k Z_k+(1−η_k)Y. If merged frame kills y, multiply by η_k; orthogonality from idempotency recovers η_k Z_k y=0 and hence η_k y=0. The remaining equation is Yy=0, so the old patches still detect y. Because the patch idempotents generate the unit ideal, finitely many suffice to make the merged invariant linear map injective. Admissibility gives the opposite rank inequality; equal rank gives semistability and an actual invertible frame, transported through the ring comparison.

**Transfer gate, cost and test:** Needs genuine fixed idempotents, full ideal generation and local freeness; no global injectivity follows if patches cover only a proper ideal. In R=Q×Q, η=(1,0), 1−η=(0,1): the two coordinate injective patches glue exactly. Using η twice misses the second coordinate.

<a id="mechanism-101"></a>

## 101. Glue products of projective coordinates and recover each factor using units

**Source:** GLN, Results/Clauses/GaloisRepresentations/WeightMonodromy/SegreEmbedding.lean, exists_segre, eq_of_mul, segre_inj.

**Construction and closing step:** Refine an open cover until both maps have coordinate tuples with a unit each. Define all product coordinates on that same chart; the chosen units guarantee at least one unit product. Overlap changes each tuple by a scalar unit, hence products change by their product, proving compatibility under restriction and unique gluing. Conversely, if two product tuples differ by a common unit w, select a unit coordinate b′_k and a unit a′_i. From the product equality wb_k is a unit, so fixing k recovers the first projective tuple up to unit scaling; similarly recover the second. Use one common refinement for all four original tuples.

**Transfer gate, cost and test:** Requires local projective charts, units and actual shared product equality; just separately observed scalar products do not suffice. Over Q, rank-one product (2,3)⊗(5,7) determines both projective lines. Over a ring where all coordinates can be nonunits, cancellation is not justified.

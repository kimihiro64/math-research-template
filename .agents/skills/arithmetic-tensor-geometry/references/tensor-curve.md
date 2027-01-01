# Using the arithmetic tensor curve

Choose a quantity the application must recover, then find its paper in the
[39-paper source finder](tensor-curve-series.md). Use the
[series guide](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex) for the diagram and the linked paper
for the actual hypotheses. The December 31, 2026 release calls this family
389. Its edition date is December 30. For a claim about the current frontier,
check for subsequent revisions or stronger results before selecting a target.

## Select the comparison

| Requested conclusion | First source | What must survive |
| --- | --- | --- |
| A price obstruction for repeated tensors | I, Thm 2.2 | One placement, field, price extension and unbounded set of simultaneous powers |
| Identify an automorphic representation | VI, VIII | Dual convention, local type, multiplicity and the chosen coefficient embedding |
| Identify two local maps | X, Thm 1.3 and Cor 7.5 | One conjugator for the whole local group at each place on the stated factors |
| Identify a geometric extension | IX, XI–XIV | The class, its local conditions and its image under the comparison |
| Produce a cycle on a specified variety | XVI, sections 1, 3, 33 | Support on that variety, twist, degree and the actual Abel–Jacobi map |
| Realize a system on some variety | XVI.A–D, XVII | Category, constituent hypotheses, field of definition and allowed twists |
| Prescribe a full exceptional parameter | XXII–XXIV, XXVI.A | A single global occurrence and full local data at every place |
| Compare numerical periods | XXIX, sections 9, 50, 149–160 | One rational comparison respecting both realizations at all places |

For each application record the inputs, the result on those inputs, the
first map still needed and the declaration or mathematical statement that
will consume that map. A theorem about dimensions may settle a dimension
question. To identify a class, specify the class and exhibit its image.

## 1. From a price to the curve

Use [Paper I, section 2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex) for a prescribed admissible price.
The admissibility check uses an integer array at positive width $w$ and
$\phi=\exp(\tau/w)$. At every integer $a\ge2$, if the whole array of
centered residues $R_aD$ modulo $2^a$ has Euclidean norm strictly between
zero and $2^{a-1}$, require $\phi(R_aD)\le4a\phi(D)$. Check the underlying
Euclidean price axioms too. An arbitrary cost assigned to a diagram does
not define this input.

Fix an extension $H$ of that price, a number field $F$, a nonzero tensor
$T$ over $F$, fixed sites, a finite set $V$ of places, and fixed positive
$\delta,a_v$. At finite places use the log sup norm, at infinity the log
Euclidean norm, with $\ell_v(0)=-\infty$. Use the absolute value extending
the base one and local degree weights $n_v=[F_v:\mathbb Q_{v\vert\mathbb Q}]/[F:\mathbb Q]$.
The height $h(T)=\sum_v n_v\ell_v(T)$ uses **all** places.

For arbitrarily large **common** integers $k$, require an $F$-tensor
$D_{v,k}$ of the format of $T^{\otimes k}$ at each selected place with

$$
 H(D_{v,k})\le k(H(T)-\delta),\qquad
 \ell_v(T^{\otimes k}-D_{v,k})\le k(\ell_v(T)-a_v).
$$

Theorem 2.2 then gives $\sum_{v\in V}n_va_v\le h(T)$. For a contradiction
the proposed construction has to exceed this budget strictly. Check the
zero approximation, exact equality of the budgets, different subsequences
for different places and a saving tending to zero. None supplies a strict
contradiction. Do not replace this statement by the separate
[simultaneous adelic comparison](places.md), whose integral input and
laws on pairs of places and local functionals have different quantifiers.

## 2. Align three realizations

Choose one field, its covers, the prolongations, the coefficient prime,
the coefficient embedding and a marked curve at a fixed admissible price.
Maintain a table with the following three rows.

1. **Automorphic.** Specify the actual cuspidal constituents with their
   multiplicities. For the unitary convention of
   [VIII, Thms 1.1–1.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.tex), positive prime returns
   read the Satake classes on $V_\pi$. The local reciprocity parameter
   uses $P_\pi=V_\pi^\vee$. Record arithmetic versus geometric Frobenius,
   duals and twists explicitly. At ramified places keep inertia and
   monodromy. Follow the [Langlands atlas](../../mathematical-research/references/langlands-application-atlas.md)
   for the representation on which to perform a lift.
2. **Absolute shtuka.** Use the
   [GLN comparison guide](../../absolute-shtuka/references/gln.md) and
   [theorem D](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationHasShtuka.lean).
   Supply a semisimple number-field Galois action on a nonzero finite
   dimensional $\mathbb Q_\ell$-space with the compatible integral scalar
   structure and the specified heighted place system and laws. Check
   $0\le\theta$ and the actual integer trace witnesses bounded by
   $C(Nv)^\theta$ at cofinitely many places for every allowed lift.
   Retain the algebra generated by the marked group elements, its linear
   trace, and boxes for every allowed scale and index. The uniqueness
   statement uses the specified limiting comparison of boxes.
3. **Arithmetic tensor curve.** Identify the pure coefficient via VI or
   the mixed connection via XIII. List each comparison required, such as
   local Weil–Deligne, rational Betti, filtered de Rham, extension or cup
   product. Check filtrations separately when the comparison is unfiltered.
   An isomorphism of split characters supplies none of the missing extension
   data.

Write the proposed map between rows on a generator, a product of generators
and a change of basis. State which operations and marks it preserves. If a
common map to or from the GLN boxes is missing, name it. A shared Frobenius
eigenvalue does not construct that map. The two approaches to global
geometry have different definitions.

### Local test

Paper X identifies the marked global groups over Weil. At a finite place,
agreement on each cyclic Weil subgroup times SU(2) allows a different
conjugator for each element. To test a whole map, fix a global orbit of
simple factors and the Weil pointings. Use the stabilizer field and the
finite exceptional places and degree-one tuples of
[X, Cor 7.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/X/paper.tex). Test regular polynomials invariant under
**simultaneous** conjugation on the tuple. Checking characteristic
polynomials separately loses precisely this information. A comparison
after base extension still needs descent to the original field.

## 3. From zeros to extensions and cycles

For semisimple geometric weight $-1$ use XII, Thm 1.1 for the central
order. For mixed input $X$ use the distinct formula of
[XIII, Thm 1.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.tex), with $X^!=X^\vee(1)$,

$$
 \operatorname{ord}_{s=0}L^S(X^!,s)
   =\dim_E H^1_{g,S}(F,X)-\dim_E X^{G_F}.
$$

Here $S$ is finite, the finite local condition is imposed outside $S$,
and $L^S$ omits those finite Euler factors. Use the inertia invariants
in the kernel of monodromy. Orders at poles are negative. The coefficient
field, embedding and dual matter. Do not move a factor between the two
sides without accounting for its order.

**Worked distinction.** In the guide's comparison of the Kummer classes
of 3 and 5, the semisimple constituents and traces agree. The off-diagonal
period changes from $\log 3$ to $\log 5$ with the indicated Betti paths.
For such a question keep a cocycle modulo coboundaries or a marked period.
For pure weight $-1$ the calibrated regulator of
[XIV, Thm 1.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex) pairs a class with a dual class.
In the paper's order the degree of their contracted cup is $i$ times
the field-summed height. Fix the common sign and the order before comparing.

**Worked support test.** For a smooth projective threefold over a number
field take $U=H^3_{\mathrm{et}}(X_{\bar F},\mathbb Q_p)(2)$ and the image
$W$ of homologically trivial codimension-two cycles. Pair a spanning
list for $W$ against a basis of the **whole** dual Selmer space, using
[XVI, Prop 3.4 and Cor 33.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI/paper.tex).
An appended row that increases rank certifies a missing class. A
rank-preserving row certifies membership for that class. Full rank for
a restricted list of columns does not establish surjectivity.
In the discrete support formulation the relevant quotient is surface
support modulo curve support. Its finiteness suffices. Requiring it to
vanish at every small prime changes the target. A higher cycle on a
different variety, or a class after restriction to the cyclotomic tower
without the descent frame, is insufficient.

## 4. Change the price only with a comparison

For the numerical question in [XXIX](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex), fix all
embeddings. Seek a rational Betti map $f_B$ respecting the Galois actions
and a rational de Rham map $f_D$ respecting the filtration, preserving
weights and satisfying $f_D P_{0,v}=P_{1,v} f_B$ at **every** place with
the same maps. Systems generated by algebraic pairs give a positive
control (Prop 149.1). Complex equivalence alone loses rational positions.
The asymptotic result in Thm 1.1 can miss a particular system. Thm 160.2
uses a specified weighted exhaustion and exponential growth rate for
equality on all systems.

Before claiming a classical period theorem, compare the group defined by
these systems with the actual motivic group. Before claiming geometric
origin, exhibit the smooth projective realization and summand or the
precise substitute in the question. For a new problem, label the first
remaining assertion and give a concrete observation that would disprove
it.

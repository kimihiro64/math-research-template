# Worked absolute-shtuka transfer drills

These are independent elementary deductions from the definitions in the
[GLN atlas](gln.md), not purported new theorems of the GLN repository,
and not a proof of a geometric realization. Use them to test the
normalizations before attacking a target.

## 1. Exact modification degree

Let A_i, B_j be two decreasing finite flags in the same n-dimensional
vector space V over a field, with A_0=B_0=V and eventually zero. Set

$$
d_{ij}=\dim(A_i\cap B_j),\quad
m_{ij}=d_{ij}-d_{i+1,j}-d_{i,j+1}+d_{i+1,j+1}.
$$

The quotient of A_i intersect B_j by the sum of
A_(i+1) intersect B_j and A_i intersect B_(j+1) has dimension m_ij,
since the intersection of these two denominator subspaces is exactly
A_(i+1) intersect B_(j+1). Thus m_ij is a nonnegative integer.
Telescoping gives sum_j m_ij = dim A_i - dim A_(i+1) and symmetrically
sum_i m_ij = dim B_j - dim B_(j+1); both sums over the full grid give n.
Weighted telescoping yields

$$
\sum_{i,j}(j-i)m_{ij}
=\sum_{j\ge1}\dim B_j-\sum_{i\ge1}\dim A_i
=c(B)-c(A).
$$

This is GLN's pos/typeDeg sign (j-i), not the opposite. Keep the double
graded array for joint relative-position tests: the scalar degree remains
the same even for two flags of identical dimensions with different
relative positions. Example n=2, A_1 and B_1 lines: if equal, the
only positions are 0,0; if transverse, positions are -1,+1. The
signed degree is zero in both cases, yet the modifications differ.
So a conserved degree alone is insufficient for geometric identification.

## 2. Rank-one bands, multiple bars, and dilation

Take a nonzero form alpha, 0<b<a, and T_mu ofSubspace(K alpha) for
b<mu<=a, zero outside. Then c(T_mu)=1 on the band only. The lower
leg of the left-continuous filtration has type (1,0,...,0),
the upper leg has (-1,0,...,0). For nearby dilation t>1, if t<a/b
the intervals (b,t b] and (a,t a] are disjoint; the pulled-back
flag equals T outside both. The relative position of old pullback
versus current is +1 at the lower leg and -1 at the upper leg.

$$
\operatorname{rk}(T)=\log(a/b),\qquad
\operatorname{wt}(T)=a-b.
$$

At a fixed adelic frame g, the signed degree is log density(g)
minus log(a/b), so deg>0 iff density(g)>a/b.
This agrees with expDeg=density(g)*b/a in OverIntegers.lean.
It is a finite framed-data calculation, not a construction of the
Gaussian shtuka field or a global positivity theorem.

If T satisfies IsBars for r forms and intervals, its pointwise
dimension follows by setting the two ends equal in the span/direct
conditions. The active forms are independent, so c(T_mu) equals the
number of bars containing mu. Thus rank and weight are respectively
sum of log(a_l/b_l) and sum of (a_l-b_l). Without directness, two
overlapping copies of the same line would be double-counted; keep
intersection ranks and test the actual linear dependency.

For every s>0, T'(mu)=T(mu/s). Change variables mu=s nu:
rk(T')=rk(T) and wt(T')=s*wt(T). All legs and intervals scale by s;
the relative positions are unchanged. At t=1 the modification is
trivial; t=a/b is the adjacent interval endpoint, so do not claim the
strict small-shift disjoint-interior argument covers unrestricted t.
At a=b the band is empty, not a nontrivial two-leg shtuka.

As a DVR diagnostic, when K maps to O and alpha is an O-coordinate
projection, W_1=K alpha, W_2=0 forces that coordinate into the maximal
ideal. For n=1 with O=K[[z]], the Rees lattice is zO. For a filtration
with c steps all equal to K alpha the lattice is z^c O. This check
does not justify a K-algebra map into any arbitrary p-adic ring.

## 3. Why all joint rank tests are necessary

Let U and V be lines in a two-dimensional space. The single-site
ranks (1,1) are the same whether U=V or U and V are transverse.
Their intersection, however, has rank 1 or 0 respectively. Thus
matching one-site rank counts does not determine a joint lattice,
even in dimension two.

In GLN the invariant reconstruction requires SameCounts for every
RankTest with common constant embedding and compatible model parameters.
If a proposed application provides a finite list of tests, prove that
the list separates the actual generated subobjects with the required
gap bound before calling it complete. Then recover a map using the
source theorem and check algebraic operations and composition. A
comparison of just spectra or individual traces is not such a proof.

For the finite analog, if two bases generate the same marked subspace
and the linear relations among every labeled column agree, a unique
linear isomorphism between their spans sends every labeled column to
its mate: map each linear combination using the same coefficients;
equal relation kernels gives well-definedness, injectivity, and
surjectivity. Test with three columns e1,e2,e1+e2 versus
e1,e2,e1-e2 over a field of characteristic not 2. The singleton/pair
ranks and whole rank agree, but the relation kernels differ. This shows
why even rank profiles may not preserve specified scalar relations;
the exact GLN formulas/tests and common constants matter.

## 4. A reusable scale-and-trace transfer worksheet

Use when the target involves a real arithmetic representation rather
than a freely invented model.

1. Start from a fixed representation rho of the specified number field.
   Record semisimplicity, integral lattice/order, all bad primes and
   actual integer trace growth. Verify good-prime conditions and
   which Frobenius element is used.
2. Construct a joint family of boxes for the representation algebra.
   State the common coefficient trace and pairings. Show either the
   GLN heighted-place hypotheses or independent replacement hypotheses
   which imply the exact required statement. No per-prime choice of
   unrelated local lattices.
3. Translate multiplication by p^j in scale into conjugation by the
   actual Frobenius and its inverse, with each bound at exponent zero.
   An independent trace estimate at prime-size exponent a then bounds
   a Frobenius read at theta*a. Conjugation does not bound every
   eigenvalue without additional spectral/trace arguments.
4. To recover an arbitrary vector from the trace pairing, prove the
   quantified Bdd/Vec criterion. The representing object must actually
   be low and satisfy the local lattice properties; the uniqueness
   theorem only compares in the defined Same relation. No conclusion
   of geometric categorical equivalence from this alone.
5. After applying a proven comparison, substitute its exact result into
   the target inequality. If a goal demands an actual finite-lattice
   equality, an effective constant, or exact positivity, obtain that
   additional estimate before claiming the target.

## 5. Scope and effectivity drill

A request to compare a p-adic Galois representation with a common
adelic object should route here; a task that only asks for a numerical
prime sum should route to mathematical-research and (if cancellation
is lost) earlier-together-inside. If the next step becomes a shared-label
communication bound, add arithmetic-tensor-geometry rather than
continuing the shtuka formalism by default.

If the desired conclusion is a uniform polynomial selection procedure,
the same-counts and generic-point theorems do not provide one. First
fix an input encoding, define how to compute the needed joint tests
and recover the actual support, and show a polynomial bound on the
number of tests, their precision, and the full selection computation.
A finite observer certificate which can be checked cheaply after being
given does not furnish a cheaply discoverable certificate. Use
the same original objective and verify its reduction and recovery,
not a model whose scalar conservation law ignores discrete feasibility.

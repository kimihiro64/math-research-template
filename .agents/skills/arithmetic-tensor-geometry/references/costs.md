# Planar costs and the two-error test

Source for the formulas below — [Arithmetic tensor geometry, introduction,
“Planar spectral functionals and the two-error bound” and “Lower bound per
copy”](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L217-L300).
Use binary logarithms throughout this sheet. The reference switches to
natural logarithms in some later applications.

## Exact lower and upper bounds

Fix a nonempty finite set $S$ in the Euclidean plane. At a site, group
all its tensor factors. For $\varnothing\ne I\subseteq S$ let $\Delta(I)$
be half the perimeter of its convex hull, the segment length for collinear
points, and zero for one point. For a positive integer $d$ define

$$
D_I(d)=\sum_{j=1}^d\bigotimes_{x\in I}e_{x,j}.
$$

Use unit factors outside $I$. For a product $Y$ of independent such
diagonals, the common logarithmic value for the reference's compatible
complex spectral systems is

$$
w(Y)=\sum_{\nu=1}^r\Delta(I_\nu)\log_2 d_\nu .
$$

For a wire between two sites use the distance between them. For the ordinary
trivial valuation a nonzero scalar has zero cost. A zero tensor has logarithmic value $-\infty$.
Never assign the diagonal formula to a general array just because it uses
the same indices. Prove a restriction **from the array to the diagonal** for
a lower bound, or **from a wire product to the array** for an upper bound.

Suppose $Z$ is an ordinary sum of $m\ge1$ local restrictions of wire
products. For summand $k$ let $C_k$ be the sum over its wires of distance
times log dimension. The supremum $\mathcal P$ in the source satisfies

$$
\mathcal P(Z)\le U=W\log_2\left(\sum_{k=1}^m 2^{C_k/W}\right)
\le\max_{1\le k\le m} C_k+W\log_2 m,\qquad W=\Delta(S)>0.
$$

For $W=0$ take $U=\max_k C_k$. Group coincident sites first. At one
functional the middle expression with the actual block prices gives the
exact price of the direct sum with disjoint blocks at **every** site.
Local maps add the blocks at the common output. This proves the upper
bound for an ordinary sum, even if summands cancel. To assert equality
give a reverse restriction or a matching lower bound. Apply the formula
before maximizing if the same functional has to serve several blocks. A sum of powers with a selector common to all
copies pays once for that selector. Independent selectors can cost linearly
in the number of copies.

## Simultaneous errors

Check an entrywise identity $Y=Z+G+L$ in the same format and bases. Here
$Z$ has entries in $2^{-b}\mathbb Z$ and $G$ in $2^q\mathbb Z$, for integers
$b\ge0$ and $q\ge1$. Bound the Frobenius norm of $L$ in that identity.
A small residual in one entry or an average signed residual does not give
this bound. Write $D$ for the product of the ambient dimensions, including
zero entries, and $s=\operatorname{diam}(S)$. Put

$$
e=\log_2(1+3\|L\|_F/\|Y\|_F)+\frac{b}{b+q}.
$$

Require $e<1$. In this notation the cited theorem gives
$(1-e)(w(Y)-\mathcal P(Z))\le e\,s\log_2 D+\Delta(S)\log_2 3$.
Substituting the upper bound gives the following **incompatibility test**.

$$
(1-e)(w(Y)-U)-e\,s\log_2 D-\Delta(S)\log_2 3>0 .
$$

A positive result rules out the proposed representation. A zero or negative
result is inconclusive. In the exact case $Z=Y$, use monotonicity directly
to avoid the additive constant.

For a fixed $Y$ powered $n$ times, the target cost is $nw(Y)$, the format
has $D^n$ entries, and its norm is $\|Y\|_F^n$. If $b_n/q_n\to0$,
$\|L_n\|_F/\|Y\|_F^n\to0$ and $\log_2 m_n=o(n)$, the largest wire cost
must be at least $nw(Y)-o(n)$. Recheck every term if the base tensor,
placement, or dimensions change with $n$. In particular, $e_n\to0$ alone
need not control $e_n\log_2 D_n$ for a growing base format.

## Check a rank comparison on a cut

For the [determinant argument in Theorem 2.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L402-L482),
write down the actual row and column maps. Check these points before
optimizing a proposed variant.

1. Prove that the block and its two local indices determine distinct
   matrix entries. Different blocks may share rows or columns. To compute
   the target norm from those blocks, check the zero complement. To use
   their common size as the target rank, prove that rank separately.
   Two copies of an identity side by side have the rank of one copy.
   Two on the block diagonal have twice that rank. Counting the very
   same copy twice invalidates the disjointness argument.
2. Select a block using the sum of squared errors. Keep the ranks of the
   approximant and of its sum with the divisible error separate. A nonzero
   minor of the latter can require different row and column index sets.
   Apply divisibility and the real upper bound to that same minor.
3. Before estimating the determinant, account for the part of the squared
   error already forced by the kernel. Try a scaled identity in the
   projection estimate and optimize the combined bound. Check zero error,
   zero rank, and the sign of the coefficient multiplying rank before
   substituting a lower bound. Report a one-cut result at its actual scope.

## Check projected cuts before averaging

For the [Gaussian cut integral](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L483-L537),
fix a direction first. Put every site at the threshold on the lower
side. For a proposed proper lower side, take the half-open interval
from its largest projected coordinate to the smallest coordinate
outside. A reversed or empty interval has length zero. A tie cannot
create a new split. Check that the intervals separating a given set
of readers partition its projected range exactly once.

Prove integrability before averaging. With a standard Gaussian, use
$\sqrt{2\pi}/2$ on the range and $\sqrt{2\pi}$ on the maximum.
Calibrate on a translated segment and require its actual distance
per bit. Coincident positions cost zero. Check the log base and
the treatment of zero rank explicitly. A loss uniform in the cut
is charged against the total proper weight. Apply the separate sum
test below before using the result on a trace.

## Check where the maximum is taken

When a sum is priced by the most expensive summand, first specify the
allowed summands and whether the additive allowance is uniform in their
alphabet sizes. In the [three-site example](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L522-L539),
the maximizing summand switches with the cut. Taking the maximum after
averaging loses this information.

For a finite nonnegative weighted sum of log ranks on proper cuts, try
these controls before optimizing weights.

1. Combine repeated and complementary splits. Discard zero weights.
   Doubling a rank-one tensor tests the allowance of one bit per unit
   of weight. If just one split remains, check the ordinary rank bound
   on that split. If no weight remains the price is zero.
2. For two different splits, find two readers together on the second
   split and apart on the first. Reverse the roles for another pair.
   Give each pair its own shared label of the same growing size and
   form the direct sum. Compare its price against **each** summand
   across the full family. On every other cut check that the rank of
   the direct sum is at least the rank of either nonzero summand.
3. Reject a uniform allowance when the excess grows without bound.
   Keep separate any case with restricted summands, a size-dependent
   budget or a different spectral functional. A product formula alone
   does not certify the sum step.

If a proposed remedy uses relative entropy, normalize the positive
summand ranks within each cut and the proposed values across summands.
Check the direction of the divergence by expanding its logarithms.
Compare proportional rank rows with a pair whose proportions reverse.
A zero-weight row must have no effect.

Also rescale every proposed value by the same factor. The proportions
stay fixed while the log price changes. Keep each signed mismatch
between the measured and proposed summand prices in the calculation.
Before claiming a saving for the actual tensor, prove that one admissible
functional realizes all the values used in the sum.

## Specify where equality is needed

Before rejecting a price after a sum test, write the comparison needed
for each tensor. Distinguish agreement on every tensor, a common upper
bound on all tensors, and exact values on the chosen inputs. Check that
one admissible point meets the required comparisons simultaneously.
An optimizer chosen separately for each input can give inconsistent
prices for a product or direct sum.

When upper bounds suffice on the output side, look for a reverse
inequality on just the inputs. Try recovering a full label from a
connected family of smaller labels. Verify the local recovery maps,
sum the upper prices at the same scale and compare with the known
price of the full label. If these totals agree, check which individual
prices are forced. If there is slack, keep it in the final comparison.
Test a disconnected family and a zero scale separately. Charge the
direct sum at the common point before reporting any saving.

For a prescribed label, inspect only cuts of positive weight when
testing whether its readers receive the full scale. A missed reader
set costs zero on that cut. If different summands use different cuts,
apply the same local output maps first. Fix the nonreader padding
coordinates and check that each induced cut is still proper. A rank
bound on the resulting submatrix can then enter a diagonal test on
the retained sites.

On a line, test a single wire between the two extremes before fitting
all distances separately. If a common point attains the extreme length,
use the triangle inequality through two arbitrary intermediate sites.
Check that all three upper bounds sum to the extreme length. For a
reader set with gaps, compare it with the wire joining its extreme
readers and with an enclosing interval. Include repeated coordinates,
partial ties and a placement of zero width. This test concerns one
ordinary point. Require a separate argument for a supremum or for
compatibility across places.

## Screen shared-label networks

Check connectivity after each single deletion before using a formula
that requires every label to be essential. Count repeated labels by
index. A disconnected family and a connected family with redundant
labels need separate handling. For a proposed exact price formula,
prove that one point realizes the chosen weights and that every other
admissible point costs at least as much as some member of the search
family. When only a weighted cut upper bound is available, rejection
excludes that bound on the stated cuts. Record that narrower conclusion.

Try a direct diagonal recovery before searching over weights. Include
all repetitions and the unit cost of a constant term. Verify strict
comparisons by outward rounding or integer arithmetic. For multiple
budgets, test one witness against every budget. A lower certificate
can combine normalized costs with nonnegative weights to rule out a
simultaneous strict improvement. Keep equality cases and unresolved
searches distinct. Replay an exact boundary, two individually feasible
but incompatible caps, and a successful case with a duplicated term.

## Check a proposed spacing

Fix the order, the width and the rows before comparing placements.
For a positive width use normalized consecutive gaps, allowing zeros.
For each reader set include every gap between its extreme readers.
Check that one point realizes the input prices jointly. Include every
summand by index. Treat zero width separately.

For a log of a sum of exponentials with affine losses, put cost plus
charges minus target in each row. Use the same log base throughout.
Check the sign with a single row, then duplicate it and check that
the margin falls by the log of two. Retain nonaffine errors separately.

Test optimality by moving toward each gap in turn, including gaps
of length zero. Weight the derivatives by the rows' normalized
exponential contributions. Check the direction of the inequality
for the chosen objective and justify sufficiency by convexity or a
matching dual bound. Test equality on the positive gaps. For a dual
test include the entropy term, handle zero probabilities explicitly
and round the upper bound outward. Record which orders, weights and
points the certificate covers. A bound on a difference needs joint
control when both prices vary.

## Check simultaneous ties in clipped costs

When several terms pay only positive excess, retain the mandatory
cost and each clipped excess separately. Record the signs before
assigning weights. Use the full cap above the threshold and zero
below it. At equality keep the whole interval. For an optimality
certificate require one vector of tied weights to satisfy all column
tests simultaneously. A different vector for each test can hide a
direction that improves the total.

For affine inputs, include intersections of the clipping planes
with faces of the placement simplex. When using minimax, check
compactness, convexity and the signs of all multipliers before
taking derivatives of a fixed weighted sum. Validate a candidate
with independent primal and dual evaluations in the original units.
Include a zero-margin case and a control in which each column can
pass alone while no common multiplier works.

## Transfer a certificate between error budgets

Check strict positivity of the remaining approximation weight before
dividing by it. Compare both error charges per unit of that weight.
Keep the signed approximation term intact and include the normalized
entropy in the comparison. Verify the transfer direction for the full
objective. A conservative upper budget can certify a win. To reject
the original prices, use a lower budget with a matching upper bound on
gain. An unresolved search or a failed upper-budget test cannot do so.

Use integer powers for rational logarithmic thresholds where possible.
When the input is a squared norm, check the sign of each side before
squaring again. Keep equality distinct from strict feasibility. Replay
an absent error, exact exhaustion of the remaining mass, an interval
that straddles that boundary and a case where separate rounding loses
a strict gain. Retain the original units and the scope of any rejection.

## Choose shared maps before truncating a signed expansion

Check the legal changes of basis on each leg. An arbitrary permutation of
a product alphabet may fail to factor into local maps. Average the squared
norm with spectator coordinates present, then select one admissible map for
the weighted sum over every incoming branch. Separate good choices for
different branches do not define a contraction of the original array.

Keep a real error and its full complement together for the first cutoff.
Delay the split by divisibility until after the norm tail has been removed.
Check both tails on the same number of factors, including the denominator
replaced by a divisible factor. Prove the signed partitions match before
combining the estimates. Preserve equality on the specified cutoff side.

Allow a variable positive weight per occurrence of an error. When the
one-step cost is affine in that weight, compare the log derivative with
the cutoff fraction. Check the allowed range and the zero-cost cases.
Compare the optimized bound with a fixed weight after paying the entire
entropy and placement price. Replay a win with the original inequalities.
For a rejection, use a bound valid for every allowable weight. Distinguish
a failed search on a rational grid from a proof over the continuous family.

## Check rank compatibility before pricing a proposed decomposition

For a tensor built from integral copy labels, exhibit the identity minor
on each tested cut. Separate the labels crossing the cut from assignments
fixed on either side. Removing a correction divisible by an integer greater
than one preserves a unit determinant modulo that integer. Check whether
the remaining terms can supply the required rank. Independently compare
the rank after removing the small real error with its Frobenius bound.
Apply any joint determinant estimate with its actual denominator and
precision hypotheses. A single impossible cut rejects the proposed maps
even when its price is attractive. Passing the cuts does not construct maps.

Use a relative precision for small positive multiplicative costs. Enclose
each root by comparing integer powers on both sides before summing the
terms. Test with a strict gain lost by rounding every term up to the same
absolute mesh. Include a price control rejected by rank and a second one
passing the cut checks. Keep the price threshold separate from arithmetic
realizability.

## Combine two error bounds on an actual contraction

Start with an integer coefficient indexed by the output and the internal
assignment. At a contraction append the original input word, then use the
same permutation for every local factor. Include the column sign exactly
once in the coefficient. An integral check changes that coefficient and
creates no additional correction position.

Prove a bijection from first-stage branches to their masks. Expand each
surviving branch over subsets of the remaining positions, or prove that
overlapping choices vanish. Verify that summing the second choices
recovers the first branch with its signs. State the final estimates for
one realization across all boundary entries. Derive this invariant from
the allowed operations so that the conclusion is not an input.

For a volume equal to width times boundary size, compare the initial
log norm per boundary unit with the decay per volume unit. Solve for the
width needed to reach the prescribed accuracy. Do the same for the net
divisibility rate and round the final exponent in the proved direction.
Check which constants are uniform in boundary size. The geometric
construction must supply the size identity and the initial norm bound.

## Optimize the width after finding a gain

A positive margin at one pair of cutoffs can require an impractically
large width. To minimize the width for fixed prices, first prove that
an admissible witness at one width still works at every larger width.
Charge the initial norm before solving for the required rate. Use the
least admissible precision cutoff only after proving the sign transfer
for the full price, including entropy.

At a trial width seek either a witness or a separating cutoff. For an
exclusion, prove the best possible norm bound fails at that cutoff and
at every smaller one. Prove that even the best price is nonpositive
there and that no larger cutoff can win. Check endpoint optima of the
weight separately. For a win, replay the original inequalities at the
supplied weight. Certify the first feasible integer width by checking its
predecessor and using monotonicity. If a sign interval contains zero,
refine the enclosure or return unknown.

Record whether a width is optimal for a fixed price model, one specific
bound or the arithmetic construction. Keep all geometric and rounding
constraints visible when interpreting the result.

## Prioritize the source theorem and preserve the order of quantifiers

Before refining a numerical parameter, trace the main statement to the
first unproved implication it uses. Check whether the comparison relation,
its compatibility laws and the existence of the required spectral system
have actually been established. When any of these is missing, prioritize
the missing proof or a reusable result that supplies it. A sharper price
for one family does not discharge a general existence hypothesis.

In an asymptotic modular comparison, first identify a restriction of
direct copies with a sum of maps sharing one label at every site. Check
this in both directions with the same entry heights. For transitivity,
split the copy exponent and choose the outer maps first. Count the outer
copies and input words separately. The common denominator of each kernel
entry and its absolute size require the sum of the site heights. Increase
the inner accuracy to cover both losses and the number of terms. Keep a
spare bit for adding residual errors. Verify that this accuracy is fixed
before choosing the inner maps and is independent of their heights.

Only then bound the heights of the composite maps. State the cutoff
beyond which both witnesses are available and check every larger power.
Keep the claims about representatives separate from descent to classes,
closure under semiring operations and monotonicity of flattening ranks.

## Retain the two errors separately

Use the [modular approximation theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2065)
when the two residuals have different costs. Assume existence of a modular
spectral $k$-flat. If proving existence inductively, check the dimension
already available. Use a shared-label product in that flat and take
$\mathcal P_k$ over the **whole** flat for the chosen real or complex field.
Write $M$ for the even radix, $M\ge2$, to avoid confusion with entry count.
Require the same decomposition with lattices $M^{-b}\mathbb Z$ and
$M^q\mathbb Z$ respectively. Set $\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)$,
$\beta=b/(b+q)$, $\theta=1-\alpha-\beta>0$ and
$K_A=\max(0,\mathcal P_k(A)-w(Y))$, with $K_0=0$. Then

$$
\theta(w(Y)-\mathcal P_k(Z))
\le\alpha K_L+\beta K_G+\Delta(S) H_2(\theta,\alpha,\beta).
$$

Here $H_2$ is Shannon entropy in bits, with $0\log_2 0=0$. Upper-bound
each price uniformly before testing for a contradiction. If $b=0$ and
$L=0$, the entire right side vanishes, even with nonzero $G$. In particular
an integral lift modulo two has price at least $w(Y)$. For $G=0$ the
source also allows arbitrary $Z,L$ over the field with $\beta=0$.

## Check what rescaling does to a determinant

When a change of scale improves a bound at one place, use the same
minor at every place. If each entry of a square matrix over a field
is multiplied by a nonzero scale raised to the sum of a row weight
and a column weight, factor those powers out. The determinant scales
by the power whose exponent is the sum of all row and column weights.
This holds for integral weights, including negative ones.

For example, index rows and columns from zero to n minus one. Dividing
entry (i,j) by two to the power i+j divides the determinant by two to
the power n(n-1). For a nonzero rational determinant the negative of
its 2-adic valuation increases by exactly n(n-1). Preserve the signed
value until the end. Truncating at zero can hide a factor already
present in an integral determinant.

Test the zero determinant separately. For a nonzero minor, look for
divisibility in its common numerator after cancellation. When using
a rank estimate, specify the ring, the modulus, the lift and the rank
of the lifted matrix. A new basis bought at one place must preserve
the same determinant or include its exact multiplier in the price.

## Fix the lattice before comparing primes

A rational spanning list can give a spurious modular rank drop.
Specify the ambient lattice and the rational image being tested.
When the test concerns every integral point of that image, require
the projected samples to generate its intersection with the lattice
over the integers. If the test instead uses the image of an integral
map, justify any replacement by the intersection or track the index
and its prime factors. Rational lifts and integral lifts differ.

State which choices precede the prime. To combine information across
different sample sets, exhibit the same integral quantities recovered
from every set. Verify divisibility on those quantities before taking
a product over distinct primes. If isolating a single prime by adapting
coordinates to a witness, check that the theorem allows a new lattice.

As a diagnostic, multiply each column of an identity matrix by the
test prime. The rational image is unchanged. Check that the proposed
generating condition detects the missing unit vectors.

## Charge a rational readout on the selected minor

When samples require a rational right inverse, identify the original
matrix, the right inverse and the matrix in which the approximation
error is small. Verify the right inverse identity before using an
identity-matrix bound. A totalized inverse at a singular input can
give zero error for every approximation. Handle that input separately.

Keep three integers visible. Record what clears the retained term,
what divides the correction, and what clears the readout. To preserve
the correction modulus, multiply on the right by the integral version
of the readout. Compare the resulting minor with the same minor
before clearing. Count a common scale once for each column of the
selected minor. For independent tensor copies first check the product
of the one-copy scales, including every mixed word. If the estimate
does not specify the surviving rank, check the required gap at every
rank the estimate allows.

For a test, use the diagonal matrix with entries one and two and
the right inverse with entries one and one half. A correction with
a two in its second column can become odd after applying the inverse.
Check the correction again after clearing and charge the corresponding
determinant scale. Also test a repeated column and reject the inverse
identity there.

## Count distinct vectors in a determinant

When columns are linear combinations from a shared list of vectors,
label each term by its vector. The scalar multiplying that vector can
vary by column. Verify the vector itself is the same wherever its label
occurs, after any common change of basis. Keep the scalar costs.

Expand by multilinearity. A repeated label gives proportional columns,
so the term vanishes. For an additive lower bound on the total weight,
take the cheapest distinct labels available in the union of the lists.
Check the sign of the weight in the final inequality first. Reverse the
optimization for an upper bound. Charge any determinant multiplier and
the cost of summing surviving terms in the norm being used.

For example, suppose each nonnegative integer weight has at most two
labels. A surviving term with five columns has weight at least four,
from the weights 0, 0, 1, 1, 2. Five independent coordinate vectors
can attain it. If the two weight-zero labels give the same vector,
every term of weight four vanishes. The weight bound alone cannot
prove that a minor is nonzero.

If a label denotes a different vector in each column, two occurrences
can give independent vectors. Expand into one shared list and include
the cost of that expansion, or avoid the distinctness argument.

## Charge denominators shared across rows

Before bounding the rank of a matrix of rational evaluations, list
the points where each denominator vanishes. If the denominator is
common to all rows and nonzero at the sampled columns, clearing it
rescales columns and preserves rank. A denominator that varies by
row can change the rank. Keep columns meeting zeros separate until
their contribution has been proved. Include the degree, size and
valuation of any common multiple in the cost.

For a test over the reals, choose distinct numbers a_i. Evaluate
t / (x - a_i + t) in row i at x = a_j for each column j. Let t
tend to zero through positive values smaller than every nonzero
pairwise distance. The diagonal is one and all other entries tend
to zero. Arbitrarily many independent rows therefore arise from
constant numerators and linear denominators. Clearing the product
of all denominators raises the numerator degree in x to N - 1 for
N rows. With a single shared nonzero denominator and constant
numerators every row is proportional to the same vector instead.

When taking limits, state which functions stay fixed and which
may change with the sample. A bound for each fixed Taylor expansion
needs a uniform remainder estimate before it can be used on a
sequence of different functions.

## Separate detection from the cost of a comparison

When a contradiction uses a label and a guess, name the source of the
labels, the test that distinguishes a match, and the independent
reason the test can be evaluated cheaply. Check which input each map
may read. A formula using the whole label can give a perfect test and
consume all the information the lower bound charges for.

For exact scalar output, form the table on all label and guess pairs.
A sum of products of a label function with a guess function gives a
matrix factorization. Check both an explicit factorization and a rank
lower bound. A normalized cyclic character sum is a useful control.
Inspect its entire table even if each entry has a short description.

Before transferring this check to an operator model, identify what
the lower bound actually limits. Record the local operators available
per input, the common list of blocks, changes of basis, workspace and
simultaneous error. A model can allow sums of arbitrary length while
restricting local access. Exact scalar width alone does not settle
approximation by such operators.

## Recheck scalar rank after amplification

Keep a score for one guess, the sum of errors over all wrong guesses,
and the rank of the entire table as three distinct quantities. A code
with bounded pairwise agreement can give a low-width scalar comparison.
Charge each position and symbol, and say whether the cost of obtaining
the codeword from local data has been included.

After taking entrywise powers, compare the absolute diagonal with the
sum of absolute off-diagonal entries in each row. Strict diagonal
dominance forces full rank. A small width for the original score
therefore need not survive amplification. For a block test track the
fraction of rank inside each block separately. Check the allowed
operations before replacing it with the scalar matrix of fractions.

## Check the information in a sampled rank test

For a full column rank test, count the rows and columns first. Two
rows cannot certify independence of three columns. For example, the
first two rows of the three by three identity matrix lose a direction
that the third row restores. Fix the column family before increasing
the number of rows. If the model also changes, prove separately how
the results at different sizes combine.

For polynomial entries, bound the degree in each variable of the
actual minors. Add the degrees in each determinant product before
taking a maximum. Account for any common factors removed. On a grid
of all roots of unity of order M in each variable, inversion by the
geometric sum recovers the coefficients when every variable degree
is strictly below M. Otherwise exponents can agree modulo M. For
example, the polynomial z cubed minus one vanishes at all cube roots
of unity. The five fifth roots distinguish its two coefficients.

When using a finite place, work in a field containing the roots and
check the normalization in the inverse transform. In each variable
the inverse divides by M. This is a unit at two for odd M, while
division by four alone costs two bits at two. Include any cancellation
in the numerator before measuring the final loss. Count all grid
points when they become separate terms in the construction.

When both sides are measured, compute the rank that must survive.
For an invertible middle matrix of size N over a field, a left map
of rank p kills at most N-p dimensions of the image of a right map
of rank q. The product therefore has rank at least max(0,p+q-N).
This is sharp for the identity with coordinate selections. In size
four, the first two rows and the last two columns give zero. Taking
the last three columns instead forces one common index.

Use a nonzero minor of the guaranteed size in the arithmetic
comparison. Charge both changes of coordinates in its upper bound.
Keep the same row and column sets under every field embedding.
If the proof needs the surviving size to be a fixed fraction of N,
check that fraction before searching. A single surviving direction
can have a different cost per dimension.

## Test what a signed trace detects

Before using a trace comparison to recover a map, write each
representation and its signed multiplicity. On a full matrix block
over a field of characteristic zero the ordinary trace pairing
detects every entry by testing against the transposed matrix units.
A weighted trace detects that block only when the net multiplicity
is nonzero. First justify any passage to full matrix blocks and
check that the available tests span what you need.

For example, subtract the traces of two identical copies of the
same action. The difference vanishes on every product, even on
the identity. The identity on a nonzero space is never nilpotent.
Use the common action to cancel an actual pair of isomorphic
summands when the consumer permits this. If the maps vary with a
parameter, check that one identification works throughout the
required domain. A match at each sample alone may fail to give
such an identification.

## Test what stays bounded when a witness changes

Record which data can depend on the search size and the uniform
bound used to pass to the limit. For example, the monomial of
degree N has leading coefficient one and passes all vanishing
tests of orders below N at zero. On every smaller disk inside
the unit disk these witnesses tend to zero. No single nonzero
polynomial passes all the tests.

One useful repair for polynomial responses is a fixed bound on
degree in every variable. Normalize by the maximum absolute
coefficient after verifying that it is positive. Over the complex
numbers the normalized coefficient vectors then have a convergent
subsequence with maximum absolute coefficient one. Check that the
desired conclusion survives the limit. Degree can drop and a
strict inequality can become equality. When discarding a tail,
bound it after the same normalization on every set used by the
consumer.

## Check which variables a norm estimate changes

For an operator acting in x while retaining the label y, write
the bound first at fixed y. If the constant is uniform in y,
take the same outer norm in y on both sides. For instance a
bound from L2 to L4 in x gives a bound from joint L2 to the
L2 norm in y of the L4 norms in x. A joint L4 conclusion needs
an additional estimate in y. Check whether a proposed kernel
actually integrates in y or simply passes that label through.

Test the difference on a uniform probability space of m labels.
Use an input that is the product of a fixed x function and the
indicator of one y label. If the operator preserves that label
and the output in x is nonzero, changing the outer norm from L2
to L4 costs a factor of m to the power 1/4. This factor persists
even for the identity on a one-point x space. A fixed finite
budget for labels can absorb it. A uniform statement over all
sizes has to explain what pays it.

## Keep the same random labels in a contraction

When computing a fourth moment, list every occurrence of each
random phase, including conjugates. For independent uniform fourth
roots of unity the phase average keeps exactly the terms where
each label has equal multiplicity on the two sides, when each
side has two slots. The exponent difference lies between minus
two and two, so only zero is a multiple of four. The two possible
pairings intersect on the all-equal label. Count that intersection
once. With real random signs an imbalance of two survives as well.
Changing the phase alphabet can change the comparison.

## Keep the evaluations fixed across finite tests

When a search tests functionals on a rational vector space, write
down what must stay fixed as the finite test set changes. A linear
separator on the space of functionals need not be evaluation at one
vector. On each finite span it is evaluation at some vector. To see
this, take a basis of that span. The map sending a vector to its
list of basis evaluations is onto, since a proper image would give
a nontrivial linear relation among the basis functionals.

Include the target and every fixed error direction in each such
span. Clear the denominators of their separator values once. The
realizing vector can change at each stage while these integer values
stay fixed. A bound on the values gives no bound on the height of
the realizing vector. If the error directions change, check the
denominators again before claiming a uniform cost.

Test the distinction on finitely supported rational sequences. Give
each coordinate functional value one. Any finite list is realized
by the indicator of its index set. No finitely supported sequence
realizes all the values at once.

## Charge an uncontrolled remainder in two ways

If each message has an extra output, measure both its alphabet
size and its magnitude after the same scalar observation. Check
the error on a difference of messages before claiming separation.

For example, take $N\ge 1$ equally spaced messages, spacing
$\delta>0$, and period $M\ge N\delta$. Suppose the observed values are

$$
y_i=i\delta+M k_i+e_i,\qquad 0\le i<N,\quad
k_i\in\mathbb Z,\quad |e_i|<\delta/2.
$$

For distinct integer labels the unperturbed difference is at
least $\delta$ in absolute value, even after a period shift.
The two errors together cost strictly less than $\delta$.
Hence a code that determines the observed value must distinguish
all $N$ labels. Equality in both error tolerances can merge
neighboring labels. For $N=1$ the counting test is vacuous.

Check the nearest multiple of $M$ again for a size estimate.
When $M=N\delta$ and $N\ge 3$, shifting the last label down by
one period leaves magnitude $\delta$ before errors. If instead
$M\ge 2(N-1)\delta$, every unshifted label is at most half a
period from zero, so $|y_i|>i\delta-\delta/2$. At half a period
the two nearest multiples tie and the same size estimate holds.

## Independent messages and shared choices

When a comparison reads a sum from separate inputs, record which
participants see the same random choice. For independent local
messages, try conditioning on each message and resampling its input.
Test whether changing the running sum by the difference of two such
draws costs entropy. Check the decoder range and the score gap for
every nonzero shift before adding the costs.

A common random choice can change this argument. After conditioning
on that choice, some shifts may have no gap even when the averaged
test separates every shift. Check the order of the quantifiers.
Account for the common choice on the actual tensor. Check limits
separately if the model permits degeneration.

For a coordinated comparison, expand the decoder on the actual
aggregate alphabet. If it factors through a cyclic sum, try a finite
character expansion. Count the common choices times the frequencies,
including every factor that depends on a local input. Verify the score
gap on that same expansion. Then compare the selected symbol with the
table of symbols over all choices. Hold the other inputs fixed and
check whether this table recovers the input. A small expansion can
coexist with a large table of simultaneous responses.

## Keep one approximant for all exclusions

For a tuple in a Zariski closure, combine the finitely many polynomial
nonvanishing tests into one product. Verify that it is nonzero at the
target before selecting a single approximant. For a scalar target,
shifted determinants can exclude unwanted eigenvalues simultaneously.
When errors vanish on a common subspace, test which eigenspaces inject
into its quotient. Count their ordinary dimensions, with all block
multiplicities. Generalized eigenspaces need a separate argument.

Keep the allowed direct sums for each input in the statement. Check
the weighted bound on a permitted sum before drawing conclusions
about an individual block. An unused block in the global list can
satisfy an isolated existence claim.

If templates can have arbitrary spectra, enlarge the finite test
alphabet to include a representative eigenvalue of each operator in
each nonempty type. Check existence over the field being used. These
choices need no common eigenvector. For a missed target, count all
copies with a mismatched eigenvalue in a single coordinate per type.
Account for the same permitted sum across types. Compare the resulting
total dimension bound with the actual growth rate allowed for the
list. A reciprocal error price can still be too small.

## When the decomposition varies between tests

Write the quantifiers with a separate decomposition for each test.
A bound that holds for every fixed decomposition may allow a different
bad test for each one. Look for a per-test upper bound depending only
on the shared discrepancy. Sum those bounds over the common test list.
Check disjointness of the actual reads for each output and identify
which cells are reused between outputs.

For a product of sums, record the sum of row widths as a local count.
The full expansion has one choice from each row. Charge the product
of widths before collecting terms, and include any outer sum over
proposed outputs. Specify which count the cost theorem accepts.

## Charging a shared rank error

If all local letters agree with their replacements on a common
subspace per cell, write a split column inclusion for each subspace.
Check that each summand uses at most one letter per cell. Test the
whole sum on the tensor product of those columns, including the
identity on the external register. Bound the lost rank there.

For successive layers, telescope the difference of ordered products.
Reusing a subspace through a layer requires an invariance proof.
For a Zariski limit, substitute a whole tuple at a time in every
occurrence, keeping the same replacement at repeated reads. State
the resulting closure membership separately from the existence of
an actual computation with a small correction.

## Reversing a controlled operation

Check which party has the resource bound. Exchanging the roles of
the registers can change which party must provide memory. For a
controlled addition, test whether local character transforms reverse
the shear while keeping the same controller. Verify the inverse over
the working field, the sign convention and the action on every
auxiliary coordinate.

Assemble the control blocks before composing the operations. Sum the
block ranks and the ambient dimensions on the same register. When
reusing a controlled matrix, substitute one matrix into every occurrence
in the polynomial test. Bound the cost of its block decomposition
over all controls separately from the rank of the correction.

## Packing repeated blocks

Keep two totals. List each type once when measuring the list, and
count every copy when measuring memory. Check that the same splitting
works for all letters and survives the whole sequence of layers.
Different controls may require different copy counts.

To save on interaction, give each copy a distinct slot and row within
its type. Prove that local encoding followed by decoding is the identity
and that the joint action leaves the row coordinate unchanged. Bound
both the interacting width and the full padded dimension, including
unused slots. If the comparison needs one row count throughout a
closure, choose it before the approximating point. A bound on width
alone gives no reduction in the number of scalar summands.

## Interpolating powers in polynomial closure

Fix every external dimension first. To recover a tensor power,
record the multiplicity of each coordinate in an entry. Use a common
basis of monomial evaluations from actual permitted points. Check
that a separating linear form on those evaluations would contradict
polynomial closure. One family of coefficients must work for every
entry. Within each power term, reuse the same point and correction
at every position.

Count the terms at fixed format and charge the cost of summing them.
A polynomial bound in the power can have an exponent that grows with
the original dimensions. Check the order of the two limits before
discarding any interpolation cost. Include the constant monomial and
allow an empty middle index for a zero correction.

## Comparing an exchange with straight transport

Fix the sites, spectral point and scale for the entire comparison.
For a coordinate representation, freeze only the unused coordinates
at each site. Derive the pairs of equal labels from the target entries.
A mask comparing two active endpoints can supply the very wire being
priced.

Compute the price of straight transport with every auxiliary wire.
Cancel unchanged wires only in the price difference. Retain them in
the baseline and in the ambient dimension used for relative errors.
Charge the sum of the implementation and its correction before taking
logarithms. A strict excess can force one expensive summand without
specifying which one. Prove that the required distances coexist at
one point before invoking that implication.

## Pricing a rank correction

Factor the actual correction through its rank. Verify the local
contraction with both inputs gathered at one site and both outputs
sent from another. At coincident sites multiply the local factors.
When composing expansions of independent wires, keep the index
multiplicities in the sum. A zero rank gives the zero tensor directly.

For positive rank, subtract the cost of straight transport. Weight
each extra path length by the log dimension of its own register.
Add these costs and compare their sum with the middle length times
the logarithm of the ratio of the full dimension to the rank. Count
this saving once. Check it at the same point and scale as the target.

## Composing repeated operations

Separate the row that passes through unchanged from the labels
that visit a table. Give each register its own input and output
port. Prove the local formula for one pass. When joining passes,
sum each intermediate variable only at its port. Check this also
when both ports share a site. An independent change of basis at
each port has unit cost once its local implementation is proved.

Keep the full row dimension on its path and the full external
alphabet on its own path. If both lengths agree with straight
transport, subtract that baseline before estimating excess. Pay
for padding once at the total row length. Only the extra length
of the short labels multiplies their log dimension. Require one
point and scale for every pass, the baseline and any correction.
A bound on the total listed dimension does not count the number
of scalar terms in a different test.

## Joint cost before a uniform cap

Apply Earlier, Together, Inside to the full comparison. Start at
the last exact decomposition before any maximum over summands.
Use a common positive baseline, retain each relative upper bound
and add in spectral values. If costs are scaled logs, exponentiate
at the same scale before adding. A common cap may charge a costly
summand twice. Keep every free packing parameter until both its
padding cost and its contribution to the wire dimensions are present.

Check which readers actually occur in the comparison. If paths
share a reader, bound the label on their union by the sum of their
lengths. A separate connecting edge can be redundant. To discard
unused sites, prove that regrouping preserves the required pair
prices, with a positive scale for the occupied set. Use that one
scale in both the upper and lower bounds. If the argument also
uses other tensor values, prove their preservation as well.

Reinsert the result into the final complexity inequality. Report
the original and improved exponents with all size and error
conditions, and keep the unrounded comparison for new candidates.

## Keep the shared choice inside the support

Before multiplying local list dimensions, retain the selection at
each cell. A type must occur in an allowed decomposition of the
actual memory dimension. Form the product of these local supports
for one common control value. Take the union over control values
only after building each product. Moving the union inside the
product can combine incompatible choices.

When the action of a type tuple is independent of the witness,
charge each tuple in this union once at the product of its local
dimensions. Prove the restricted list still represents every split,
including repeated copies, through composition and closure. Keep
the original register dimensions and error charge. If the action
depends on the witness, account for that dependence before merging.

Separate the weight of the complementary tuples. Check that the two
weights add to the original full product, and insert the restricted
weight into the final comparison. A permissive selection may save
nothing. Membership in the allowed support alone does not establish
that any approximation attains a tuple.

## Measure the gap against an attainable construction

Use identical inputs, dimensions and error budgets on both sides of
the comparison. Price a direct construction through the final test,
then check if it is optimal in its regime. For example, if exact
scalar responses force distinct permitted types of positive dimension,
recover the control from these types before charging the tuple list.
An exact implementation can then give both sides of a sharp bound.
This lower bound need not persist at positive error.

For joint polynomial closure over a field, partition the allowed
approximants into finitely many families by the sets of types in their
lists. If every family had a separating polynomial, the product would
separate the target from the full union. One support therefore retains
all tests at once. Allow unbounded repetitions within a support. Choose
a support for each input to minimize the cost of their joint union.
Minimizing each separately can miss overlaps. An attained minimum
does not give an algorithm to decide membership in the closure.

Record the previous and current thresholds, the best verified
construction on the same domain, the raw gap in the final comparison,
and the unresolved hypotheses. Report an unavailable bound explicitly.
A newly measured deficit identifies the cost still to remove. It need
not be a decrease in that cost.

## Check what survives a common error

For a simultaneous scalar target, inspect the exact subspace where
all letters agree. Even one nonzero vector there can project to a
nonzero joint eigenvector in a permitted summand. Distinct response
words give independent vectors within a block. To isolate one word,
successively apply an affine operator killing a competing word and
fixing the retained one. The operators need not commute elsewhere.
Charge the resulting independent directions against the dimension
of the type, even if several words use the same block.

In a polynomial closure the target need not admit that agreement
space. Test whether a common quotient survives instead. A linear
map intertwining all letters and recovering a nonzero output gives
a nonzero left eigenvector on some copy by linear separation.
If the converse is needed, verify that scalar multiples of the output
remain admissible and can be lifted to the required source. Count the
inputs that pass this test, and recover their independent coordinates
inside the same compatible union. Other cells need only permitted
coordinates if they are never used for decoding.

Do not assume either a vector or a quotient persists under passage
to the limit. Distinguish positive error at the target from a limit
of positive-error realizations. Benchmark both against the same
final cost and report exactly which regime has been eliminated.

## Price an interpolation before relying on its limit

On a univariate grid of size $m$, multiplication by polynomials of
degree at most $r$ is exact on inputs of degree below $m-r$ under
a change of nodes. Use one interpolation basis change for all
letters. Move the nodes along one affine parameter toward a collision,
then specialize the full polynomial test at zero. A coordinate that
is constant on the target nodes can be altered by a polynomial
vanishing there to eliminate an exact quotient on the starting grid.
Include that extra degree in the shared error budget.

A single template reaching many targets can be more expensive than
one small type per target. If each coordinate takes at most $B$
target values, a nonconstant polynomial of degree at most $h$ hits
them at at most $Bh$ parameters. The entire tuple therefore covers
at most $\max(1,Bh)$ distinct words. For repeated copies, compare
the sums of the degree charges and dimensions before choosing a
copy. Count the independent slots within a type on the same support
used by the final comparison.

Check whether degrees really measure the boundary being charged.
A capacity bound for this degree budget does not exclude a smaller
common error from a different multiplication space or a different
choice of basis. A limit losing all exact quotients still has to pay
for its full dimensions.

## Charge a common multiplication space

In a commutative integral domain, let V be a nonzero finite register,
A the span of 1 and all letter functions, and U the largest subspace
of V with UA contained in V. Charge dim V minus dim U once. This can
be smaller than a polynomial degree bound.

For a finite alphabet, let N be the positive number of letter and
value pairs, counting each letter separately. Check whether
(8N + 1) times the loss is strictly less than dim V. If it is, at
most dim V distinct words can occur by evaluation. To test this,
bound the dimension of the span of products of 4N generators by
twice dim V using the subspace form of the Petridis argument.
Separate each word by a product of at most N factors. For two or
more words, the product of two distinct separators vanishes on all
the marks but is nonzero in the domain. Multiplication by it gives
a second independent family. Handle zero or one word directly.

For a list, sum actual losses before selecting a copy. Charge the
full dimension of any discarded copy. Check the evaluation of the
whole word on each remaining copy. This test cannot be transferred
to arbitrary operator limits, rings with zero divisors or partial
readings without proving the corresponding hypotheses.

## Check what local corrections can change

For each allowed reading, identify the map from local inputs to the
ambient register. Work with the entire fiber of a fixed ambient input.
When the reading must vanish on a refinement, compare the image of
the refinement with the kernel of that map. If the kernel is contained
in the image, the reading descends to the ambient image. Extend it by
linear duality, then check which global subspace actually contains the
extension. A local choice per matrix entry can still give a zero matrix
against one common observer.

If every further map is surjective, choose a linear section before
selecting any entries. Along a nested sequence compose sections in
order. This preserves earlier readings simultaneously. Sections along
a sequence need not agree on every path in a branching diagram.

Charge the two-error comparison after this check. Include the equality
case with the uncorrected identity. Specify which geometric operation
can produce a nonzero correction before optimizing height or rank.

## Keep one observer across levels

When auxiliary choices form a filtration, allow all deeper choices
before identifying the first essential component. At a fixed level
check that further choices are directed by common refinement and
that their images in the same finite dimensional space can only
shrink. Then minimize image dimension. A single strict loss in any
direction would contradict minimality. Check that the reading of
interest still survives at the minimum.

Choose a vector in that image with a nonzero reading and normalize
it before choosing a lattice or forming tensor powers. Prove the
integrality of the chosen lattice. Price the same vector at every
level and in each cost comparison. Equality of ambient images
preserves the vector but can change its representatives. To keep a
specified representative, prove the stronger lifting statement for
the maps between local spaces.

## Test every last choice on the same witness

When a nonzero reading uses finitely many pieces, minimize the
cardinality of a supporting family before choosing its order. Prove
that smaller families have zero reading. Keep the original witness
while removing each possible last piece and computing the resulting
overlap. A separate test for every removal can still evaluate the
same scalar. Before using the family size as a rank gain, compute
the joint image or exhibit independent input directions.

When a test descends to a boundary, retain the kernel of its map
back to the earlier pieces. Verify that every proposed test vector
in that kernel lifts, and that changing a lift leaves the reading
unchanged. Repeat these checks for the entire set of constraints
if the procedure descends again.

## Preserve constraints through successive projections

At each step keep the linear space of compatible lifts, including
the constraints inherited from every earlier step. Check that the
parent reading vanishes on the kernel of the projection to the next
space. Transfer the reading to the image and test **only** inputs
that lift back. A functional extended to the ambient space can take
arbitrary values outside that image.

To preserve a specified input with reading one, start on its line.
Recover the parent at each step and verify that its reading is still
one. When the last step yields a signed sum, check the total mass
and clear every coefficient with a common denominator. Record that
denominator and the number of terms separately. A shorter description
in a different space needs a separate rank and height comparison.

## Combine rational tests with a finite choice of coefficients

For two complex readings that are linear over the rationals, keep
the original rational input space. To encode their common kernel by
one sum, try successive primitive roots of unity of orders 4, 8, 16
and so on. Test cancellation on the entire input space. At each
failed choice, record the new equation on the pair of readings.
To prove it is independent of earlier equations, act on both outputs
with a map linear over the field of the earlier roots. Preserve all
earlier zeros and break the latest one. Count the dimension of the
space of pairs and retain the nonzero original pair in the kernel.

Record the number of choices, the degrees of the coefficient fields
and the input heights separately. A finite list of coefficients
need not give an effective test for equality of the readings.
Recompute the rank over the field of the original inputs. One
complex coordinate can retain many rational dimensions.

## Test a rank saving when the permitted inputs vary

For each test write its domain as well as its value. Some inputs
may have no lift to that domain. Keep them in the surviving set
if the test only excludes inputs that give a nonzero reading.
For a rank bound, restrict to the span of the survivors over the
original field. Applying a test to a sum can require a new lift.
Check whether it exists before treating the survivors as a subspace.

To improve the bound by one, compare kernels on the same source.
First show that every vector killed by the restricted measurements
also dies in the target quotient. Then construct a vector killed in
the quotient which still reads nonzero on a surviving input. Use
rank-nullity and price the construction separately. A correction
of one scalar reading can cost less than recovering the full vector.

Test a domain consisting of a single line in a plane. Two inputs
outside the line may sum to a detectable vector on it. Also test a
correction that vanishes on every survivor. It gives no witness of
strict kernel inclusion.

## Select corrections against the current residual

When different inputs admit different tests, try to turn each
successful test into a constraint on one fixed finite-dimensional
space. Start with the entire space. For each proposed correction,
exhibit an input still in the current subspace that the new
constraint excludes. Prove that the combined construction keeps
all earlier exclusions. Check both inclusions on the original
inputs, even when a test uses an auxiliary lift.

Record the dimension before and after the update. Charge a step
only for a strict decrease. Check that stopping covers every
detectable input and state what happens if none are detectable.
A finite selection argument may require a choice of a witness at
each step. Give a way to find that witness before claiming a
running time. Price the selected objects separately. A decrease
in the dimension of the inputs only transfers to the target rank
with a proved comparison.

Try two proportional tests followed by an independent test.
Recheck the proposed witness for the second test against the
first constraint. Also try replacing a constraint in a way that
restores a previously excluded input. Reject that update even if
its new test is nonzero.

## Test the part missed by two projections

When a proposed measurement uses two projections, write their
reconstructions on the same linear space as $R$ and $S$. Check
the reconstruction maps and their costs before using them.
Apply the ordered difference $(I-S)(I-R)$ to the input. A vector
killed by both projections passes through this difference unchanged.
To certify joint detection, try to make the difference vanish on
the required space. Keep the $SR$ term in the calculation.

For a local argument, check the difference on each generating
piece. Prove that the pieces suffice. If the pieces come from a
cover, identify the boundary of a remaining class on an overlap.
Check that the first projection fixes this boundary before splitting
the difference into local terms. Repeat the check at the lower
degree, including degree zero. Verify that changing the local
choice preserves the measured class.

As a failure test, add an independent direction killed by both
projections. A check restricted to the two images misses it. As
a positive test, use the coordinate projections of a direct sum
and verify the difference on the entire input. A proof of joint
detection still needs an independent argument that either reading
is available at the claimed price.

## Price an approximation on a representative

Before imposing a uniform approximation bound, check whether a map
can move the input to a smaller set while fixing its class. Prove
that both readings factor through this class and that the same move
works for the comparison. Charge any cost of implementing the move.
If only a restriction of the input space is fixed, verify membership
there before narrowing the approximation domain.

Keep the global conditions needed to define both readings. For a
family of shifts, check separation from the forbidden values on the
full domain and reserve enough local error margin for the same shift.
Select it before the inputs over which it must work uniformly. Test
a move that preserves one reading and changes the other, and a map
that fits perfectly on the smaller set but hits a forbidden value
elsewhere. Both must fail.

## Construct one coefficient vector for a family

For complex samples $s(y)$ and target values $t(y)$, rotate every
candidate by the same conjugate target value before comparing them.
To find a complex linear functional with a uniformly positive real
margin, separate zero from the closed real convex hull of all the
vectors $\overline{t(y)}s(y)$. Check every input, including limiting
configurations. Keep the cost of realizing the functional in the
allowed class of operations.

When a later step needs only a zero set and a strict relative fit,
a positive pointwise scaling can help. If
$\Re(f(y)\overline{t(y)})>d>0$, use the factor
$d/(1+|f(y)|^2)$ and expand the squared error. Verify that every
required zero is preserved and that the scaled map is allowed for
the comparison. Charge the original coefficient vector separately.
A variable multiplier can destroy linearity or arithmetic validity.
Test a pair of opposite rotated samples and a family tending to
zero before accepting a proposed uniform margin.

## Test pairs before fitting one function

If the available scalar readings form an algebra on a compact space,
take its uniform closure. Keep the functions whose conjugates are
also in the closure. Map each input to all these readings together.
If the target is constant on the fibers, it descends to the compact
image. Apply complex Stone-Weierstrass on the image to recover the
target. A failure gives one pair indistinguishable by every such
reading. Real readings and unit-modulus quotients with reversible
numerators and denominators are useful starting points.

For noncompact domains, check boundedness and extension first.
A pair in a compactification can consist of limiting points. Prove
compactness of the original test set before claiming that the same
pair is attained there. Keep the approximation cost separate from
density. A quotient can require many terms and large coefficients.
Check that denominators are nonzero on the test set and that any
extension has an allowed zero locus. Arbitrary sums of products with
conjugates need their own zero-set proof.

## Measure the dimension used by a shared linear decoder

When the input coordinates may vary freely, fix the output features
and the field. Compare the span of evaluation vectors on the full
domain with their span on the restricted domain. A basis gives one
decoder attaining the span dimension. Every other common linear
decoder must contain those vectors in its image. Duplicate features
or existing linear relations cannot create a saving.

If a direction disappears, take a linear functional that vanishes
on the smaller span and is nonzero on the larger one. Realize it
with admissible coefficients. If a later step only needs inclusion
of the lost set in a zero set, check that inclusion and retain a
point that prevents the zero set from being the whole domain.
Trace the effect to the final cost, especially when the field or
the rank being measured changes. A restriction on encoding the
inputs requires its own feasibility check.

## Keep one observer when the samples shrink

For a downward directed family of images in one finite-dimensional
space, select an image of least dimension. A common refinement with
any later image preserves the selected image. Choose a normalized
observer there only after verifying that its reading is nonzero.
The observer can stay fixed while its representatives change.

Check exact span and the size of the coefficients needed for recovery
separately. Small entries can still span the entire target. If the
entries are bounded by $1/B$ for $B>1$, reconstructing one from
their scalar powers of degree $d$ needs total absolute coefficient
weight at least $B^d$. Keep the same samples and normalization in the
upper bound. Two operations having the same scalar output does not
supply a bounded transfer between them. Record which choices are
made before the neighborhood, the power and the coefficients.

## Check collisions before optimizing coefficient size

Choose one input after fixing all finitely many measurements. If it
and its negative have the same measurement vector but target values
one and minus one, any decoder misses by at least one on one sign.
Check the collision after all actual maps, including any auxiliary inputs.

For an infinite list, check whether agreement with zero on finitely
many entries controls the output within each requested tolerance.
Choose the finite list before the two inputs. Both inputs must agree
with zero on that list and may depend on the tolerance. Do not claim
a single collision on the whole list. Keep raw samples and their images
under further maps separate.

## Charge scalar levels through a fixed operator

Suppose one complex linear operator L on m coordinates models
multiplication by a scalar c. For every B > 0, obtain an actual
measured vector u with B times the norm of Lu - cu strictly below
the norm of u. This strict inequality excludes zero measurements.
The input may change with B. Keep L fixed across all scales and
all scalar values to be counted.

Outside the spectrum, choose B greater than the norm of the inverse
of L - cI. The inverse bound rules out the requested vector. Thus
there are at most m distinct values, by the characteristic polynomial.
For nonnormal operators a single small tolerance can be misleading.
Prove that the measurements satisfy the estimate on the original
inputs and charge any conversion of these values to geometric sets.

## Center readings with rational ambiguity

Suppose finitely many local sections have r generators modulo
rational constants at one germ. Clear each relation and prove that
it holds up to one fixed rational constant on a neighborhood. Take
the common neighborhood before selecting any sample or decoder.

Use additive readers giving the same value to the same constant.
Subtract a common reference row, sampled in that neighborhood.
Each cleared relation now holds exactly for the differences.
The resulting matrix and any common linear postprocessing have
rank at most r. The reference point can differ from the germ center.

Check the real error, divisibility and denominator on the same
postprocessed matrix. A bound on the number of sections alone
does not supply a strict saving. Check the cost of realizing
independent target labels using those readings.

## Test whether the reader can supply the answer

If a reader can depend on the requested output, try to realize
arbitrary rows at one repeated observation point. Use the same
inputs for every row and preserve all calibration constraints.
Check the identity matrix to measure how much this freedom costs.

Then restrict the rows to measurements of the original data. If
all observations have value one under the same linear functional,
subtract a common reference and use a basis of its kernel. Choose
the input representatives before choosing the column probes.
Verify separately that the probes on those representatives recover
the requested labels within the allowed errors. A small kernel
can discard the very distinction the test is meant to detect.

## Test the labels on an integral relation

When several outputs use one linear representation, form the map
from integer coefficients to the original input differences.
If you split the map onto its image, preserve the integer lattice.
Inspect the residual matrix for an entry that is a unit at the
working prime. An all-divisible residual might contradict the price
of recovering an identity table.

Apply the relation before estimating individual errors. Every
shared linear probe cancels on a null relation. Test the remaining
signed sum on a label occurring at a unit coefficient. Check whether
isolating that label forces a specific minimum error. If beating
the floor forces a duplicate or zero row, construct the copying
matrix before choosing the output columns and price the entire
reconstruction. Keep the existence of a passing test separate
from the cost conditional on passing it.

## Trace the cost of passing to a common image

If an ambient relation cancels every linear probe, go back to the
local representatives. Choose them simultaneously and construct
selectors that kill the shared part. Test whether the selectors
still distinguish the representatives after taking the quotient.
In an exact sequence identify the kernel with the image of the
preceding map and trace the relation through both maps.

Measure the dimension on a finite witness subspace when the whole
group could be infinite dimensional. Compare the resulting lower
bound with an independently proved upper bound on the same image.
A bound on the ambient space alone says little about its kernel.
Check separately whether any local reading extends to that space.

## Fix the image before choosing the sample size

When a rank bound loses the full dimension of an ambient space,
try selecting a single input that lifts after every permitted
restriction. Check whether finite support lets the next representative
avoid the previous new region while retaining the shared region.
If this can be iterated, test all sample sizes on a single domain.
A bound depending on that domain may suffice.

Check what a query sees. Every function of identical ambient inputs
has identical values, including nonlinear functions. A selection of
local subsets can distinguish the representatives. Account for the
information in the selection itself before claiming a cheap encoding
of the resulting table.

## Check a local match before projecting

When comparing two lifts of the same input, compute their signed
difference on the overlap. If a connecting map is involved, verify
that one transition gives both the difference after comparison and
the required connecting image. Preserve that choice on smaller
regions where the measurements are made.

Subtract the proposed correction on the original space. An exact
match after projection places the remainder in the comparison
kernel. Check whether it comes from allowed corrections on the two
sides. Charge any part that still has a nonzero connecting image.
Test this for all permitted choices of the initial lifts.

## Test corrections over larger coefficient spaces

If the comparison has an additive left inverse, try corrections
over the larger space. Prove the recovery identity before passing
to the quotient by allowed side corrections. Apply the same left
inverse to the correction and the residual. A persistent original
obstruction must survive every such choice, even if the choice is
made after seeing the residual.

An abstract splitting says nothing about its arithmetic cost.
Before using it for a cost upper bound, price its coefficients,
its description and its effect on the error terms.

## Remove a local input before measuring the cost

When two local representatives feed a comparison, check whether
one vanishes after a single refinement made before all queries.
Keep the other region unchanged. Local vanishing near each point
does not give vanishing on a prescribed union.

Test the two remaining restrictions against one common correction
on the union. Allowing unrelated corrections can erase the very
obstruction being measured. Check which choices leave the joint
test invariant before searching over representatives. Count a
rank saving only when the corrected output realizes it.

When deleting a set to save rank, compute its closure and compare
the cost of that closure with the allowed dimension. Record the rank
saving on the same input at the required depth. For a finite union,
check whether intersecting the neighborhoods and combining proper
cuts forces one fixed part to pay full price before any measurements
are chosen. Distinguish a lower bound on the price from the upper
construction needed for a contradiction.

If the witness must survive changes to both inputs, keep all images
in the same finite-dimensional target. Minimize dimension over
adverse refinements that admit common refinements. Take the directed
union over allowed choices of the old input, then minimize over
shrinking queries. Prove monotonicity and directedness at each step.
Select one vector in the resulting space and recover witnesses in
reverse order. A common vector may still need different representatives.

When extending an additive reading, identify the subgroup on which
its values are forced. Compare rival descriptions on a common
refinement and keep one extension for all summands. Establish any
needed continuity, norm or height bound separately. If a normalized
subtraction makes one contribution read zero, evaluate the residual
with the same reading before crediting any saving.

When many readings must use one representative, fix a lift and map
changes in the kernel of the ambient map to changes of all readings
at once. On a finite test span over a field, check every linear
relation annihilating that image on the requested adjustment. Duality
then puts the adjustment in the image. Record which refinements and
tests precede the choice of lift. A fixed nonzero total removes one
direction of variation. Check the ambient rank, coefficient sizes and
denominators separately before charging a smaller cost.

For approximation on a compact carrier, record the order of the
probes, shifts, deleted sets, lift, carrier and detecting map. Verify
which probes extend to the region where the selected cycle bounds.
In a punctured normed vector space, if the induced homology maps
differ, the straight segment must hit zero at some input. There the
norm of the difference is the sum of the endpoint norms. Keep that
point dependent on the maps and prove any uniform margin separately.
A carrier chosen after the probes can change when they change.

If repeated lower bounds leave no working detector, build a wider
one with an explicit return on the actual domain. For a compact
carrier inside a coordinate chart, try a finite cover by equal balls
whose doubles stay in the chart image. A straight homotopy within
the spare radius can preserve every homology reading with one return
map. Record the target shape, number of coordinates, tolerance and
auxiliary data sizes separately. A positive tolerance on each carrier
does not give a uniform precision budget. Keep exact recovery as the
test for every subsequent reduction in width.

### Discretizing a geometric detector with positive tolerance

When a return tolerates coordinate error on a compact carrier, try a
finite grid cover with a shared binary scale. In the maximum norm on
complex coordinates, round both real components and add their errors.
Define faces using balls with a common point on the carrier image.
Normalize nonnegative distance weights that vanish outside the balls.
Check that their sum is positive and that **every** allowed weighted
average lies within tolerance of each common point. This gives a map
on the entire complex, so a single return can work simultaneously for
all subordinate continuous encoders.

State the cover radius and the mesh before minimizing the label count.
Record when the carrier is chosen and whether it varies with the class.
Integer labels still have heights. Real weights and a continuous return
carry costs of their own. Check these inputs before using the finite
description for an arithmetic comparison or an algebraic construction.

### Sharing one detector with a prescribed witness

If representatives vary after restriction, first identify what must
be recovered independently of the restriction. Quotient out the
ambiguities of the readout and verify that an actual nonzero input
survives. Check that the measurement on admissible representatives
surjects onto this same space after every allowed restriction. A
finite basis can then be lifted on one carrier for each restriction.

To prescribe a particular lift of a nonzero input, subtract its
current lift from the desired representative. This difference must
belong to the kernel. Add the difference times a linear functional
taking value one on the chosen input to the section. Recheck all
admissibility constraints, especially any that are nonlinear.
Verify the left inverse on the entire input space and the exact
value on the chosen input. Count the input dimension separately from
the sizes of the varying carriers and the ambient rank in the goal.

## Entries to include in a calculation

| Quantity | How to audit it |
| --- | --- |
| $D$ and $\|Y\|_F^2$ | Count all entries separately from the sum of their squared magnitudes. |
| $b,q$ | Check every reduced denominator and the minimum divisibility across the actual residual. |
| $\|L\|_F$ | Square, sum over the full array and take the square root. Bound amplification by local operators. |
| $m,\max C_k$ | Count all actual summands and the most expensive one, including corrections. |
| Final margin | Round the target down, costs and errors up. Use an upper error endpoint only after verifying a positive cost gap. |

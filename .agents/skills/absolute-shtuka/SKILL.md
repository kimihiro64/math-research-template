---
name: absolute-shtuka
description: Study or apply global shtuka constructions, adelic lattice and filtration geometry, two-leg Frobenius flow, arithmetic rank realizations and representation-to-shtuka transfer. Distinguish GLN's Gaussian model from Scholze's geometric framework.
---

# Absolute Shtuka Research

Use when a mathematical obstacle depends on comparing arithmetic data across
primes or scales through one common object, realizing a Galois representation
geometrically, or constructing a global Frobenius/leg correspondence. Do not
activate for ordinary prime estimates or local linear algebra without such a
comparison. For an ATG cost argument use
[arithmetic tensor geometry](../arithmetic-tensor-geometry/SKILL.md) as well.

Read the relevant portion of the [GLN construction atlas](references/gln.md)
for actual declarations, hypotheses, and proof dependencies. It pins the
anonymous December 25, 2026 GLN release, not a certified equivalence with
Scholze's shtuka theory. Use [transfer drills](references/transfer.md) for
explicit filtration calculations, common-observer reconstruction, and
failure diagnostics. Recheck upstream revisions when citing current results.

## Choose the object before the notation

| Desired mechanism | Object to investigate |
| --- | --- |
| A common rank/degree invariant with moving modification sites | Adelic framed datum, jet filtrations, band functions, relative positions |
| A genuinely common arithmetic object recovered from joint observations | Gaussian invariant subfield and equal rank-test counts |
| Two realizations of one datum related by arithmetic scaling | GLN two-leg embeddings, Frobenius flow, reflection, determinant/density |
| Comparison of local Galois data across primes | Heighted place system, boxes, trace pairing, Frobenius and scale compatibility |
| Geometry over the integers with an actual sheaf or moduli interpretation | Scholze's separate Spec(Z) framework; prove a bridge to it rather than identifying names |

State the original theorem and the exact missing implication. Describe the
proposed object, the map from the original arithmetic inputs, its common
observable, and the recovery map back to the original theorem. Construct at
least one nontrivial example before imposing a universal definition.

## Construct the joint realization

1. Choose the base number field, rank, local coefficient fields, lattice,
   valuations and actual places. Include the archimedean normalization and
   bad primes. Specify what remains fixed under changing primes or scale.
2. Specify the action (dilation, Frobenius or both), domain of every leg,
   local modification data, and the relative-position sign convention.
   For an adelic frame check rational-basis covariance and determinant
   density; do not identify an arbitrary frame with a compatible shtuka.
3. Use one global object with all local comparisons, not a separately
   chosen best realization at each prime. A finite jet flag gives a
   Rees-type lattice; a full family of rank tests can specify a Gaussian
   invariant object. The joint tests must include overlapping reads,
   intersections, multiplicities, and signs needed for the final result.
4. Prove existence from the actual inputs and uniqueness at exactly the
   equivalence relation used by the theorem. In GLN, some equalities are
   only in a normalized limit of flags, not literal equality of finite
   lattices. Check completeness, nonemptiness, saturation and any required
   tensor-product comparison before invoking a reconstruction theorem.
5. Identify the arithmetic consequence: a degree identity, bound on
   matrix coefficients, trace estimate, realization, or correspondence.
   Carry its hypotheses, quantifiers, constants and exceptions all the
   way to the original conclusion. A beautiful construction is not yet
   a proof of an unrelated conjecture.

## Build a failure carrier and its opposing sign law

For contradiction proofs, read [common-object obstruction construction](references/obstructions.md). Work backward from the actual bad witness and the desired nonzero pairing. Build the two classes in one ambient setting, prove isotropy and a separating nonzero readout, then independently prove the sign/orthogonality restriction on the admissible perturbations. A finite common-label cancellation drill in that reference explains the distinction between an exact witness extractor and a uniformly discoverable polynomial selector.

## Exploit the structural laws

- **Degree and modification:** price every filtration jump through the
  double-graded dimensions of two flags; telescope the signed total before
  estimating individual contributions. For band functions, log-scale
  integration gives an exact rank and ordinary-scale integration gives a
  weight. See the worked identities in transfer.md.
- **Scale/Frobenius:** compare the same lattice or invariant object before
  and after the multiplicative shift by a prime power. For GLN's invariant
  field, use equality of *all* rank-test observations to transport the
  completed generated object; the two leg readouts have different density
  weights even when the constants agree.
- **Local-to-global:** use the actual trace pairing to test all required
  morphisms in both directions. Quantified good-prime and modulus conditions
  matter; low-lattice and scale assumptions cannot be omitted.
- **Together:** if individual observations lose overlap or integrality,
  make a tensor of the joint constraints before taking a bound or a limit.
  The GLN Gaussian-model patches and ATG estimates provide tools, but do
  not give an unconditional optimizer for arbitrary discrete supports.

## Audit before claiming a transfer

Open the source's exact Lean declaration, expand predicates and typeclass
instances, and trace its first use in the consumer. Distinguish an
unconditional top-level theorem from a conditional supporting theorem.
If replay is needed, use the pinned compiler and audited dependencies;
do not assert verification from proof text or a green unrelated module.

A proposed transfer is incomplete if it assumes its desired representation,
replaces field-wide gluing by independent local choices, invokes an asymptotic
equality as exact at finite scale, or treats a noncomputable choice or
ultraproduct as an algorithm. For claimed polynomial evaluation, separately
prove a finite encoding, a constructive selection rule, and a uniform bit and
operation bound over the original input domain. A rank bound alone is not
a runtime bound.

For the wider reciprocity/functoriality diagram, automorphic L-functions,
motivic applications, trace formulas and geometric Langlands, use the
[Langlands application atlas](../mathematical-research/references/langlands-application-atlas.md).
Do not confuse a finite framed datum with an established global Langlands
parameter; the actual realization and recovery arrows must be proved.
For new proof routes also use [mathematical research](../mathematical-research/SKILL.md)
and, if cancellations are lost, [Earlier, Together, Inside](../earlier-together-inside/SKILL.md).
Record the specific source mechanism that supplies the decisive step; if
there is no proved bridge, label the proposal as a candidate.

# GLN absolute-shtuka construction atlas

## Source and status

Source: anonymous [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451),
commit 9924a353b78b2920c20fdf585ae0e302d6206451, Apache-2.0,
December 25, 2026 release. This guide summarizes reviewed source declarations
and identifies entry points; it is not an independent kernel/axiom audit.
Use this fixed revision for reproducible comparisons. Read the original
definition and actual theorem body before importing or extending results.
Do not import Challenge placeholder proofs or transfer a name without
checking semantics.

Scholze's [December 2026 lecture notes](https://people.mpim-bonn.mpg.de/scholze/Jugendtraum.pdf)
give his independent vision of shtukas over Spec(Z): Deninger's prime orbits
of length log p, a Frobenius flow, local p-adic/real geometry and Gestalten.
In his [December 29 MathOverflow update](https://mathoverflow.net/questions/518553/would-a-shtuka-over-operatornamespec-bbb-z-prove-effective-results-in-numbe/519575),
he identifies GLN as apparently containing the announced shtuka definition,
but does not claim equivalence to his framework. Neither endorsement nor
rejection of that equivalence follows. A sheaf, torsor, moduli stack, or
cohomological comparison with the standard geometric constructions must
actually be supplied if that is the target.

## 1. Finite adelic data and modifications

[Results/Clauses/Shtukas/Defs.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/Shtukas/Defs.lean),
namespace MainClauses.ShtukasOverIntegers.

- Forms K n is the dual of K^n for a characteristic-zero field K.
  JetFiltration.W is a decreasing sequence of subspaces, W(0)=top,
  eventually zero. JetFiltration.c sums the dimensions at positive
  integers, without counting W(0). ofSubspace gives the order-one case;
  reesLattice imposes every extended linear form in W(j) to land in
  the jth maximal-ideal power of a DVR O with K-algebra structure.
  Do not silently specialize that algebra structure to a mixed-characteristic
  DVR if K cannot map to it.
- For flags A,B let d(i,j) be the dimension of A_i intersect B_j.
  JetFiltration.m is the double difference of d; pos repeats the
  signed position j-i with that multiplicity. IsInv compares actual
  lattices via an adapted basis and powers of an irreducible uniformizer.
  See transfer.md for the independent dimension and signed degree identities.
- BandFunction is a positive-real-indexed jet filtration, constant between
  finitely many cuts, zero below and above. right is the value immediately
  to the right; legs are the discontinuities, type is pos of the current
  and right flags. rk integrates c(T_mu)/mu; wt integrates c(T_mu).
  dilateBandFunction pulls back by mu/t; update and moveLeg specify
  changes on half-open bands. IsBars demands span and linear independence
  for every interval intersection, not merely pointwise dimension.
- ShtukaCondition is a separate predicate on a dense multiplicative
  subgroup, an indexed filtration, strictly ordered legs, and nonzero
  modification types. It requires compact support, left constancy, and
  a common epsilon for all sufficiently small subgroup shifts t>1:
  off the intervals (a_i,t a_i] the filtration agrees with its pullback;
  inside each interval relative position is the prescribed type.
  This is an explicit compatibility condition, not implied just by
  writing a structure with the name shtuka.
- FramedDatum has g in GL_n of the rational adele ring and a BandFunction
  over Qbar. lattice(g) is the rational vector subgroup whose image at
  all finite places is integral; box(g) uses the real component;
  density(g)=1/ideleNorm(det g). deg = log(density g)-T.rk.
  mulRat simultaneously changes g and acts contravariantly on the
  filtration via the dual of the linear equivalence. Iso and SameOrbit
  quotient by rational bases and the specified maximal compact subgroup.
  FramedDatum by itself does NOT require ShtukaCondition.
- FramedDatum.IsOver for an F-action requires the adelic frame to
  centralize F and all subspaces to be stable under its dual action.
  tauPart and tauStep extract embedding eigenspaces and filtration depth.
  This handles arithmetic base extension with actual compatibility,
  not separately varying arbitrary local frames.

[OverIntegers.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/Shtukas/OverIntegers.lean)
links these objects to the Gaussian far model: lentFrame, lentDirection,
FramedDatum.IsOverFld, ShtukaDatumClassOver, MultiplesModel and PhiSimple.
The latter maps a framed direction and positive band endpoints to a
FarModel; expDeg = density(g)*b/a. Check nonzero direction and b<a at
the actual consumer. This is not a proof that every possible framed
datum gives the required Galois-compatible realization.

## 2. Actual Gaussian shtuka field and two legs

All paths here are within [GaussianModel/AllRanks/ShtukaField](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/ShtukaField).

- FarPoints.lean: FarModel maps positive scale w and a continuous-profile
  condition to a subobject on a singleton. scale acts by multiplying
  scale and condition by exp(xi); act transports via an adelic GL frame
  and determinant. scale_scale, act_act, act_scale prove exact action
  laws. RankTest.value_scale/act and Formula.gap_scale/act transport
  all tests by relabeling. Do not replace the profile by just one scalar.
- Invariant.lean: SameCounts is equality for every RankTest on the common
  constants and parameter family. invariants is the subfield generated
  by the observable subobjects and approximation in formula gap.
  SameCounts.rank/apart preserve formula rank and distances;
  exists_gap_eq and exists_emb transport invariant objects while
  preserving every formula gap, requiring completeness of the target. emb_emb, emb_self, range_emb give
  composition, identity and range (the latter needs completeness).
  This is the key common-object reconstruction mechanism: observations
  determine objects in the completed generated subfield, not arbitrary
  objects in an ambient different category. The proof uses arbitrary
  finite formula tests and arbitrarily fine gaps, not a finite sufficient
  family or an effective machine.
- FrameComparison.lean: Below(epsilon,K,K') bounds solCount for every
  finite collection of labels and joint coefficient C by the corresponding
  count using K' plus epsilon*weightOf(C). Below.trans adds errors;
  Below.of_excess_le and Below.of_dist prove this global comparison from
  uniform pointwise excess/distance in the stated tensor model, using
  independent off-site coefficients. Alike means Below in both directions
  with epsilon=0. Below.of_finset proves the universal claim if ALL finite
  label subsets and every positive slack admit the comparison (not if
  only a tested finite subset works). mix_left/mix_right need Q.Off
  across the specified partition. exists_one_frame expresses a jointly
  constrained solCount after changing one frame as a constant plus a
  one-frame count with a new coefficient subobject and bounded slots.
  These are useful ingredients for preserving shared observables while
  comparing several regions or frames; the existence result does not give
  an effective family of all possible coefficient subobjects.
- Defs.lean: GenericPoint uses a countable sequence/ultrafilter
  construction; its model is an ultralimit and IsGeneric requires all
  FarTests to return genericCount. Far.Universal packages a complete
  tensor-bearing Lin with a sited embedding into a generic point's
  ultrapower whose range equals invariants. Far.universal uses
  Classical.choice, Sht W n is that Lin. Sht.incl/range_incl/exists_const
  exhibit the inclusion, range, and common constants; Sht.exists_gap_lt
  and dist_le_gap control how formula approximations recover objects.
  This is a genuine defined ambient field-like tensor object, not solely
  the filtered-adelic FramedDatum of section 1.
- Legs.lean: under World L, Arith L, HasField n, NeZero n and legField
  membership (finite arity), exists_leg₁/exists_leg₂ define partial field embeddings
  leg₁, leg₂ into Sht (matrices L) n. The generic-point evaluations
  are respectively Z and frob(log density(x.g),Z), with exact ultralimit
  readout in emb_leg₁/₂. flow_leg₁/₂ intertwine the common real flow
  with Frobenius on the leg field. act_leg₁ is invariant under the frame
  action; act_leg₂ transforms by frob(log absDet g) for g in linearGL n.
  Constants agree on the two legs, not necessarily general elements.
  legField_iff characterizes the first leg by the same diagonal value
  at every generic point. Do not extend it to all ambient Z without
  establishing membership.
- ReflectionExchange.lean: Grand.Mirror.map_leg₁/map_leg₂ interchange the
  two legs, for an actual Mirror, nonzero rank and legField membership.
  Uses density_farPoint and the closedFlow action law; not a generic
  reflection automorphism obtained by declaring a symmetry.
- StableLattices.lean: IsStable.exists_hom / mul_multAt give rational
  F-multiplication matrices intertwined by g; multAt_mul_rat gives
  conjugation under rational frame changes; IsStable.exists_linear
  supplies a rational intertwiner putting a stable frame in linearGL.
  This is useful for proving, not assuming, a common field action.
- FlowAtFarPoint.lean: sameCounts_scale, uniformContinuous_emb,
  intClosure_and_frob compare all test counts under scale and transport
  the resulting embedded invariant through Frobenius; intField_invariant
  needs rational direction coordinates. The construction's use of
  topology, invariants, generic points and noncomputable choice must be
  priced separately in any quantitative or algorithmic transfer.

## 3. Heighted places, Frobenius and representation realization

[Motives/AbelianVarieties/Shtukas](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas).

Fibre/Defs.lean is the semantics of the local comparisons. A Fibre has
base exactness, reductions red(c), antitone rank and a limiting product
exactness law. Same compares reduced flags with error <= epsilon*sqrt(U_i)
for every epsilon>0, eventually as c approaches zero from above and along
the index ultrafilter. pairing divides by U_i before the nested limits.
Mor is invariance of the direct sum under a shear map. Bdd(Y,Y',f,a) is
quantified over modulus n and depths t,t' with an exponent ratio condition;
Vec is the special map from the standard beta box to a vector.
IsLattice demands box relations and bounded scalar multiplication.
These are asymptotic metric/filtration semantics, not literal equality of
the finite modules used to take the limit.

Statement/RepresentationHasShtuka.lean:
- Spanned rho is the Z_l-subalgebra of End over Q_l generated by the
  representation. GoodPrime requires prime >3, nondivisibility of
  discriminant and trivial inertia. FrobAt requires a moderate prime
  sequence, eventually good primes, and transport to the assigned Frobenius.
- RepresentationHasShtuka W quantifies over l prime, a number field K,
  a nontrivial finite-dimensional Q_l-space, a number-field Galois
  representation rho, semisimplicity, theta>=0, and a cofinite SmallTrace
  bound C*Norm(u)^theta. SmallTrace in this application includes an
  actual integer trace witness, not just a p-adic norm estimate.
  It constructs the genuine linear trace tr valued in Z_l and
  Z : R -> W.Boxes Z_l (Spanned rho), satisfying ShtukaOf for every
  admissible positive scale sequence and index.
- ShtukaOf has low-lattice, scale invariance under size-zero factors,
  local lattice property, mutually bounded Frobenius conjugations
  between s and p^j*s, Frobenius vector exponent theta*a, uniqueness
  against any low lattice satisfying the same trace constraints, and
  multiplicativity plus the trace-pairing test for arbitrary vectors.
  Preserve the full quantifiers, AtPrimes filter and exact index regime.
- Shtuka/Defs.lean constructs the intermediate semantics IsShtuka,
  ZFacts, Facts, Changes, HeightedPlaceSystem.HasShtukas. Changes.map,
  restrict, project, product compare actual Galois representations with
  compatible trace and coefficient maps. These are conditional transport
  theorems; e.g. product requires the product representation and factorized
  trace, low lattice, and the named Small hypotheses, not arbitrary tensor
  labels with similar spectra.
- Shtuka/RepresentationHasShtuka.lean, theoremD proves the public
  representation statement from StateTheory, ElementFunctorNoiseTheory,
  HeightAverageLaws and W.HasShtukas. Its body builds an order from rho,
  identifies Spanned rho, obtains the actual trace, and uses zFacts,
  Z_frob, Z_out and Z_tfae. Trace those instances before reusing it.

Scaling/Defs.lean, TheoremC compares horizontal flags after (s,sigma)
is sent to (p*s,Frob^-1*sigma) under exact reduction at char p, for
the level/weight/height-zero data in its hypotheses. Scaling.Laws
contains quantitative estimates with M and H constraints; do not use an
exact zero-error equality without the hypothesis/limit establishing it.

Statement/LangTheorem.lean, LangTheoremOverIntegers W is a finite
spanning statement for a quotient of an actual GalRep algebra over
an adic coefficient ring. It requires Small, a good place, eventual
surjectivity and Frobenius commutation on the kernel, closedness, and
stability of the projected modulus/depth readouts for all scales 1<=s<=p
in the specified asymptotic quantifiers. Not the unrestricted classical
Lang theorem with only a Frobenius action.

## 4. Nonemptiness and theorem assembly

[BaseExistence/Main.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/BaseExistence/Main.lean):
AbelianMotives.base_exists constructs ModelBaseHypothesis using
zoned saturated curve realization, true Frobenius, spread/ground data,
composita, covers, and transfer. It has an explicit proof body.
[Model/ModelExistence.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Model/ModelExistence.lean):
modelExists_of_comparison consumes ModelBaseHypothesis and invokes
exists_placeSystem_scaling_counts; MainTheorems.lean obtains modelExists
from base_exists. Inspect the entire dependency graph and nonemptiness
proofs before claiming the abstract class hypotheses are discharged in
another framework.

[ClassicalResults/Assembly/MainTheorems/Shtukas.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Shtukas.lean):
AbelianMotives.Shtukas says there exist NoisesExist, B:Base, S:Sites,
W:HeightedPlaceSystem with Nonempty(W.In S), Scaling.TheoremC W,
Statement.RepresentationHasShtuka W, LangTheoremOverIntegers W, and
positivity for every Positive.Motive in its defined scope. The named
shtukas proof constructs these using base_exists, scaling/counts,
theoremD, theoremE and the positivity cover/periods results.
[Results/Definitions.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Definitions.lean):
shtukas_definition pairs this result with the crossings kappa
specification and nontrivial thin square filter for every Base.
periodRings and points_are_zeros_definition are separate results.
The former's definition includes operators and invariance conditions, not
a license to assume every period comparison needed elsewhere.

## 5. Application selection

For novel arithmetic constructions start from the smallest exact
finite model, then the common-observer condition, then the scale/leg
comparison or representation theorem. If the desired application requires
an all-place exact integral lattice, prove that property before passing to
a limit. A Gaussian invariant field can supply a canonical type of
comparison after SameCounts; a degree functional supplies a bound only
after a signed estimate on actual local modifications. For any claimed
Selberg/automorphic, Hodge, BSD or Diophantine result, identify the
independently verified transfer to the standard problem statement.
For optimization, a finite support case requires exact support/morphism
recovery and the cost of choosing the simultaneous data. No automatic
polynomial algorithm or equivalence to Scholze follows.

The [ATG Gaussian-model atlas](../../arithmetic-tensor-geometry/references/gaussian-model.md)
records related shared-label geometry, non-tree bounds, patch division
and exact gluing. Use it for genuinely applicable cost estimates, not to
substitute a tensor in place of arithmetic geometry.

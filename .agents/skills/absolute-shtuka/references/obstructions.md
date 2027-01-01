# Constructing a contradiction on one common geometric object

Use when the intended result is a contradiction obtained from a hypothetical failure of an arithmetic, spectral, or combinatorial statement. A common object must encode the *failure* as well as the legal configurations. It is not enough to name a shtuka or define a degree function. This is a construction method, not a theorem that arbitrary problems admit a shtuka realization.

## 1. The worked architecture in GLN

Source: [GLN pinned source](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451), commit 9924a353b78b2920c20fdf585ae0e302d6206451. These are source-level proof maps; check their exact domains and dependencies. The argument does not identify the Gaussian model with Scholze's independent Spec(Z) framework.

The all-rank zero exclusion in `GaussianModel/AllRanks` exemplifies an asymmetric proof:

1. **Ambient existence before the hypothetical zero.** `ModeratePlaces/Main.lean`, `Grand.nonempty_shtukas`, builds the arithmetic world, small chains, large settings, intersection numbers, signed/power/steadiness laws and the two-leg readout. It is not a definition asserting all desired consequences. The resulting `Shtukas n` has actual construction data.
2. **One common limiting geometry.** `Limit/Main.lean`, `Limit.exists_setting`, produces the setting from that data, preserving the scale and mirror symmetries and the tested numerical classes. The rank parameter and field hypotheses remain fixed. The classes used below both live in this setting, not separate realizations at two choices of prime or cutoff.
3. **Turn failure into two classes.** `Zeta/Defs.lean`, `Zeta.Zero`, includes the off-line location in the normalized strip, two localized data sets, a nonzero label, and its inverse-transpose/conjugate partner with determinant weight. `Zeros/TwoClasses.lean`, `Zero.HasPairs`, builds classes from generating-series residues. It uses the same admissible window, label compatibility, the far-class construction and reflected shifts. The resulting `Zero.IsPair` (defined in `Zeros/Defs.lean`) supplies isotropy `num (ξ * star ξ) = 0` and a *nonzero* reflected cross pairing `num (ξ * reflect ξ') ≠ 0`. Nonzero is not inferred just from an off-line parameter: it is recovered by a separating label/residue test.
4. **Independent restriction on the geometry.** `HodgeSign/FibreProportionality.lean`, `Base.trade`, and `HodgeSign/Primitive.lean`, `Frame.orthogonal`, construct and compare the required explicit classes and their standard-divisor ladders. `HodgeSign/DivisorPolynomials.lean`, `orthogonal_of_steps`, and `HodgeSign/PolarisationCost.lean`, `Ladder.orthogonal`, use a sign law and perturbation with independently bounded costs to force the pairing of isotropic classes to vanish. The final sign contradiction is not an estimate of the original Euler series. The cost and scale choices must survive the same common object and pairing.
5. **Compose, rather than restate.** `HodgeSign/NoPairOfClasses.lean`, `not_isPair` and `isEmpty_zero`, combine the two implications. `HodgeSign/Main.lean`, `riemannHypothesis_of_shtukas`, plus `AllRanks/Main.lean`, `riemannHypothesis`, use actual nonemptiness and analytic recovery through `CuspForms/Main.lean`. The parameter normalization there shifts the strip to the usual 1/2 critical line. Do not substitute ordinary alternating signs, an unrelated pairing, a general Hodge conjecture, or merely the well-named `Shtukas` type for this chain.

## 2. Backward design of the failure carrier

Before building large models, write the following exact interface for the desired contradiction:

- `Failure(I)` on the original input I, its concrete witness, and why that witness exists if the target fails. For algorithmic existence theorems distinguish failure of a particular algorithm from absence of a polynomial algorithm; the latter is a quantification over algorithms, not a bad finite instance.
- Ambient class object C(I), filtration in a stated category, legs, coefficient field, involution/reflection, common numerical functional and its normalization. Construct C without assuming the desired theorem.
- `encodeFailure`: produce marked classes ξ, η, precise annihilations/primitive conditions, and a quantitative *nonzero* common observation B(ξ,η). Record a recovery/separation test for nonzero, not an intuitive genericity claim.
- `isotropy`: derive B(ξ,ξ)=0 (or the actual zero baseline) with the exact same class, no independent geometric copies.
- `orthogonality`: independently prove the requisite positivity/bounded cost on all admissible polarizations ξ+tη. It must include both signs, or enough complex phases, and the scale/window constraints used by the failure carrier. A semidefinite hypothesis on the wrong cone or an inequality only for individual states cannot be polarized outside its scope.
- `contradiction` and `recover`: apply the sign/scale law to those particular classes, preserve the quantifiers and prove that the contradiction excludes every failure of the original statement. For an algorithm, also exhibit deterministic construction, exact decoding, and a uniform polynomial bit/operation bound, rather than an abstract existence of a geometric class.

If one arrow is missing, target that arrow. Do not spend the whole effort strengthening the last scalar estimate while `encodeFailure` or `orthogonality` has only been assumed. In particular, when a finite example has a costly mismatch, look for the *class that measures the mismatch* and an independent law that forbids it.

## 3. Worked polarization and finite-scale transfer

Elementary real model: on a real vector space with symmetric bilinear form B, set Q(v)=B(v,v). If Q(x)=0 and Q(x+t y)≥0 for all sufficiently small positive and negative rational t, then B(x,y)=0. Indeed Q(x+ty)=2t B(x,y)+t² Q(y). Choose the sign of t opposing any nonzero cross term and take |t| small enough. The finite quantitative version gives a choice whenever a nonzero lower bound on |B(x,y)| and an upper bound for |Q(y)| are available. Over complex coefficients rotate y by a phase before choosing the sign to test both components. The argument only proves orthogonality to polarizable directions; in a nonpositive form isotropy alone does not imply it. For example on R² with form diag(1,-1), x=(1,1), y=(1,-1) give Q(x)=0 and B(x,y)=2.

The same argument works when the allowed perturbation is t^k y and additional errors are bounded in magnitude by C t^(k+1), k≥1: a negative leading coefficient of t^k cannot be hidden by the higher-order errors. Check that cost bounds remain uniform as t shrinks. This is the finite mathematical kernel of the sign/cost comparison, not a replacement for GLN's construction or Hodge theorem.

## 4. Finite joint-label contradiction drill (optimization)

Suppose an exact reduction of an optimization problem represents progress by a negative signed directed-cut score, with supply arcs of positive weights and demand arcs of negative weights. This includes the physical-root matching gauge for cubic independent-set exchanges in the planar-p-np research project. Use this as a finite two-readout analog, **not** a claim that the graph already defines an absolute shtuka.

Let x_i(v)∈{0,1} for a common finite label set of neutral charts i; each chart has signed score zero. Each arc e=(u,v) has forwards F_e=#{i:x_i(u)=1,x_i(v)=0} and backwards B_e=#{i:x_i(u)=0,x_i(v)=1}. The common height h(v)=Σ_i x_i(v) has h(u)-h(v)=F_e-B_e, not an independent choice of arc orientation. Threshold cuts of h have total signed score

    Σ_t score({v:h(v)>t}) = Σ_e w_e max(F_e-B_e,0)
                            = -Σ_e w_e min(F_e,B_e).

Thus a strictly positive **joint cancellation** Σ_e w_e min(F_e,B_e) forces one actual improving cut. With pinned sink absent from all charts, every positive threshold preserves the pin. The threshold count is at most the number of vertices with distinct heights; evaluate from exact integer/rational counts, no fixed exchange-size assumption. This is a common-object contradiction: neutral readout from the individual states, an independent height/coarea readout, and exact recovery of a genuine cut.

This proves the extraction, not the construction of a suitable family of charts. A finite bank can satisfy the non-strict opposite inequality even on a nonoptimal input. A proposed uniform selector must prove a polynomially constructible bank with positive joint cancellation or a complementary constructive branch, for *every* nonoptimal state. Do not claim it from a large library of neutral states or qualitative degree conservation.

A stronger local polarization test uses a neutral height h≥0 (its threshold integral is zero). For a direction v with v=0 where h=0, freeze every nonzero arc difference's sign by choosing a sufficiently small rational step. On tied arcs e (h(u)=h(v)) retain the complete joint function T(v)=Σ_tied w_e (v(u)-v(v))_+. Write L(v)=Σ_{h(u)>h(v)} w_e(v(u)-v(v)). Then the two perturbations' scores are t[L(v)+T(v)] and t[-L(v)+T(-v)]. If all ties are preserved by v, this gives exact linear orthogonality L(v)=0 as a necessary condition for no improving cut. More generally, if T(v)+T(-v)<0, one sign immediately gives improvement. This replaces a vague conservation law by a concrete separating direction. Constructing such a direction (or proving global availability of a neutral height at which it exists) remains a separate problem; there is no automatic algorithm from the formula. This is a finite common-object method rather than a theorem identifying this object with source shtukas.

## 5. Review gates

Compare representations by one common separating readout and actual return map. For a Hodge-like proof, verify primitive/isotropy hypotheses, positivity on the relevant cone, uniform perturbation errors, and nonzero reflected pairing. For a cost proof, identify the precise cost theorem and include every wire, seam, error and scale correction. For complexity, distinguish the existence and extraction arrow from the difficult polynomial discovery arrow. If a source result is conditional on a realized common object, do not regard that conditional realization as a solved part of the new problem.

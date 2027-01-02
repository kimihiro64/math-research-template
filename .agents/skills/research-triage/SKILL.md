---
name: research-triage
description: "Use to choose an open problem, compare proposed research directions, check novelty, or decide if a technique transfers. Use before committing to a route, not for routine proof repair."
---

# Research Triage

Name the user's success criterion first. Settling a whole problem, improving
a record, finding a useful intermediate result and formalizing a known proof
are distinct objectives. If the user fixed a target, preserve it. Assess
routes to that target without silently changing the question.

For a full solution, apply the [full-proof check](../mathematical-research/SKILL.md#cover-the-whole-claim)
before recommending a route. A method that covers one infinite family
needs a concrete argument for the remaining inputs. If that is missing,
investigate the gap before committing to the family. Respect a request
that explicitly targets only a special case or a reduction.

## Establish the baseline

- Find the original statement, its current status and the strongest primary
  results. Check recent preprints, corrections, project results and public
  formalizations. Record versions, dates, theorem numbers and links. A
  registry or search result helps locate a source. Read the proof where
  a dependency or a reduction matters.
- Write the quantifiers, admissible inputs, exceptions, constants and
  effectivity side by side. Check for a change of normalization, fixed versus
  growing parameters, infinitely many sizes versus every large size, and
  conclusions that assume a conjecture. Look for stronger theorems that
  imply the proposed claim by specialization.
- Separate the strongest known comparison from what the project permits.
  For an independent route, trace each proposed input to its underlying
  dependencies. Exclude a consequence of a disallowed hypothesis even when
  restated as an apparently weaker bound. Keep comparisons visible.

## Closure-first admission for an open choice of full theorem

When the goal is an original complete proof and the problem is not fixed,
work backwards from a demonstrated closing mechanism, not forwards from a
famous conjecture. A candidate is not the selected research target until the
following checks have been made:

1. **Current open status.** Check the exact statement against current primary
   literature, corrections, preprints and relevant local proof records. Reject
   a settled claim, a weaker theorem, and (when originality is required) a
   simple discharge of someone else's stated conditional hypothesis.
2. **Concrete source operation.** Extract the actual proof operation and its
   hypotheses from a proved source. Instantiate it on arbitrary legal inputs
   of the candidate. Structural resemblance, a common vocabulary, or a new
   equivalent definition is not evidence that the operation transfers.
3. **Demonstrated decisive gain.** Before promoting a candidate, derive an
   original, rigorous comparison that controls the obstruction in the required
   direction. Specify the exact residual, the quantitative margin or strict
   decrease, and why the construction covers all inputs. An unproved new
   inequality of essentially the same strength as the conjecture is not a
   demonstrated gain. A certified counterexample to the original statement
   qualifies directly. A finite proof remainder qualifies only with a proved
   uniform cutoff and an executable coverage argument.
4. **Full proof skeleton.** Write the actual consuming implication and every
   remaining step, with justified closure of the hardest step and all
   complements. Separate steps with proofs from speculative gaps. If an
   essential construction or uniform estimate has no known derivation, mark
   the candidate provisional and attack that gap before committing a long
   research session. Never imply that an unsolved conjecture is guaranteed
   solvable merely because a proof plan exists.
5. **Falsification and reassessment.** Try legal equality cases, transitions,
   adversarial examples, and the first plausible counterargument. Set a
   mathematical stop condition: no decisive gain after the concrete operation
   has failed and no distinct source-backed repair remains. Preserve the
   derivations and only reopen on new mathematical evidence. Numerical tests
   are diagnostics, not proof of admission. Do not start another expensive
   scan, scaffold, or formalization to disguise an unpaid implication.

On each checkpoint, judge progress by the original conclusion: identify the
specific newly proved implication that reduces the unpaid work. If none,
record that fact and revisit admission before allocating another long pass.
A technique library is an inventory, not a reason to select a conjecture.
This gate governs discretionary target selection; it does not authorize
abandoning a user-fixed theorem or claiming that a proof is complete.
## Decide what the work would contribute

For original research, require a supported answer to each question.

| Question | Evidence to record |
| --- | --- |
| What is new? | The exact improvement over the closest theorem or a genuinely different argument, and what might already imply it. |
| Why is it interesting? | A specific phenomenon, unresolved case or mechanism the proof would explain. |
| What can use it? | A named application and an explicit implication that removes a current obstruction. |

If one answer is unknown, identify the smallest literature or derivation
check that would settle it. Keep the candidate provisional. A formalization
can be valuable on its own. Describe the new checked coverage separately
from any claim of new mathematics.

## Test transfer before investing

Extract the mechanism from the source proof. Write down the object it acts
on, preserved operations, key inequality, parameter choices, error terms
and where the conclusion uses them. Map each to the proposed setting.
Prioritize the first missing implication. For example, a bound along a
sequence of sizes needs a coverage or interpolation argument to become a
uniform bound. Recompute the exponent after any padding.

Compare candidates by the remaining work for the **same** objective. Name
the hardest missing input, plausible construction, falsification test, full
range and finite remainder. Reusable code reduces implementation effort.
It says little about an unproved inequality. Allow ties and avoid invented
probabilities. For a step toward a larger problem, show the exact arrow to
that problem and which other hypotheses remain.

Return a recommendation with source links, closest prior result, proposed
difference, first decisive test and a condition for changing course. Preserve
rejected routes with the specific reason. Reopen one when new evidence or a
changed construction addresses that reason.

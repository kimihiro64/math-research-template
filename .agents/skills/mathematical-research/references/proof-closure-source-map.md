# Proof-method source map

This is a navigation map for the [proof-closing decision index](proof-closure-mechanisms.md), not a list of independently certified solutions. It maps all 39 papers in the cited arithmetic tensor curve release and all 29 named GLN Results entrypoints, four additional build roots, and 15 library families to relevant recurring proof constructions. Each numbered card identifies the source section or Lean declaration actually used for the method. A pointer from a headline to a card indicates a relevant supporting construction, **not** a proof that the headline follows from that card alone.

Sources: [Arithmetic tensor curve series, pinned revision](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026) and [GLN, pinned revision](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). The source collection is large; this review traces selected decisive proof bodies rather than every supporting theorem or private model reasoning. Check the original statement, assumptions and theorem dependencies for each new use.

## Arithmetic tensor curve

| Paper | Source-traced mechanisms |
| --- | --- |
| I | [1](proof-closure-global-bounds.md#mechanism-1), [2](proof-closure-global-bounds.md#mechanism-2), [3](proof-closure-global-bounds.md#mechanism-3), [4](proof-closure-global-bounds.md#mechanism-4) |
| II | [5](proof-closure-joint-rank.md#mechanism-5), [6](proof-closure-joint-rank.md#mechanism-6), [7](proof-closure-global-bounds.md#mechanism-7), [8](proof-closure-spectral.md#mechanism-8) |
| III | [9](proof-closure-joint-rank.md#mechanism-9), [10](proof-closure-joint-rank.md#mechanism-10), [11](proof-closure-global-bounds.md#mechanism-11) |
| IV | [12](proof-closure-global-bounds.md#mechanism-12), [13](proof-closure-global-bounds.md#mechanism-13), [14](proof-closure-spectral.md#mechanism-14) |
| V | [15](proof-closure-joint-rank.md#mechanism-15), [16](proof-closure-global-bounds.md#mechanism-16), [17](proof-closure-spectral.md#mechanism-17), [18](proof-closure-geometric-lifts.md#mechanism-18) |
| VI | [20](proof-closure-geometric-lifts.md#mechanism-20), [21](proof-closure-spectral.md#mechanism-21), [22](proof-closure-spectral.md#mechanism-22), [25](proof-closure-joint-rank.md#mechanism-25), [26](proof-closure-geometric-lifts.md#mechanism-26), [27](proof-closure-global-bounds.md#mechanism-27) |
| VII.A | [28](proof-closure-joint-rank.md#mechanism-28), [29](proof-closure-joint-rank.md#mechanism-29), [30](proof-closure-global-bounds.md#mechanism-30), [31](proof-closure-joint-rank.md#mechanism-31) |
| VII.B | [32](proof-closure-joint-rank.md#mechanism-32), [33](proof-closure-global-bounds.md#mechanism-33) |
| VII | [34](proof-closure-spectral.md#mechanism-34), [35](proof-closure-spectral.md#mechanism-35), [36](proof-closure-spectral.md#mechanism-36), [37](proof-closure-spectral.md#mechanism-37) |
| VIII | [39](proof-closure-spectral.md#mechanism-39), [40](proof-closure-spectral.md#mechanism-40) |
| IX | [41](proof-closure-geometric-lifts.md#mechanism-41), [42](proof-closure-geometric-lifts.md#mechanism-42) |
| X.A | [44](proof-closure-global-bounds.md#mechanism-44) |
| X | [43](proof-closure-geometric-lifts.md#mechanism-43) |
| XI | [45](proof-closure-global-bounds.md#mechanism-45), [93](proof-closure-joint-rank.md#mechanism-93) |
| XII | [46](proof-closure-geometric-lifts.md#mechanism-46), [93](proof-closure-joint-rank.md#mechanism-93) |
| XIII | [52](proof-closure-geometric-lifts.md#mechanism-52), [96](proof-closure-joint-rank.md#mechanism-96) |
| XIV | [51](proof-closure-geometric-lifts.md#mechanism-51) |
| XV | [53](proof-closure-geometric-lifts.md#mechanism-53) |
| XV.A | [56](proof-closure-geometric-lifts.md#mechanism-56) |
| XV.B | [57](proof-closure-geometric-lifts.md#mechanism-57) |
| XVI | [54](proof-closure-geometric-lifts.md#mechanism-54), [94](proof-closure-geometric-lifts.md#mechanism-94), [95](proof-closure-geometric-lifts.md#mechanism-95) |
| XVI.A | [49](proof-closure-geometric-lifts.md#mechanism-49) |
| XVI.B | [58](proof-closure-joint-rank.md#mechanism-58) |
| XVI.C | [49](proof-closure-geometric-lifts.md#mechanism-49) |
| XVI.D | [50](proof-closure-geometric-lifts.md#mechanism-50) |
| XVII | [62](proof-closure-geometric-lifts.md#mechanism-62) |
| XVIII | [98](proof-closure-global-bounds.md#mechanism-98) |
| XIX | [63](proof-closure-geometric-lifts.md#mechanism-63) |
| XX | [55](proof-closure-spectral.md#mechanism-55), [97](proof-closure-global-bounds.md#mechanism-97) |
| XXI | [102](proof-closure-global-bounds.md#mechanism-102) |
| XXII | [103](proof-closure-global-bounds.md#mechanism-103) |
| XXIII | [104](proof-closure-joint-rank.md#mechanism-104) |
| XXIV | [64](proof-closure-global-bounds.md#mechanism-64) |
| XXV | [66](proof-closure-geometric-lifts.md#mechanism-66) |
| XXVI | [68](proof-closure-joint-rank.md#mechanism-68) |
| XXVI.A | [67](proof-closure-joint-rank.md#mechanism-67) |
| XXVII | [65](proof-closure-joint-rank.md#mechanism-65) |
| XXVIII | [68](proof-closure-joint-rank.md#mechanism-68) |
| XXIX | [69](proof-closure-global-bounds.md#mechanism-69) |

## GLN Results entrypoints

| Headline entrypoint | Relevant source constructions |
| --- | --- |
| `words` | [60](proof-closure-geometric-lifts.md#mechanism-60), [76](proof-closure-geometric-lifts.md#mechanism-76), [99](proof-closure-geometric-lifts.md#mechanism-99) |
| `cusp_forms_are_covers` | [72](proof-closure-geometric-lifts.md#mechanism-72), [73](proof-closure-global-bounds.md#mechanism-73) |
| `ramanujan_selberg` | [37](proof-closure-spectral.md#mechanism-37), [48](proof-closure-spectral.md#mechanism-48) |
| `riemann_hypothesis_standard_and_pairs` | [38](proof-closure-global-bounds.md#mechanism-38), [48](proof-closure-spectral.md#mechanism-48), [82](proof-closure-spectral.md#mechanism-82) |
| `base_change_induction_strong_artin` | [74](proof-closure-geometric-lifts.md#mechanism-74), [75](proof-closure-joint-rank.md#mechanism-75), [80](proof-closure-spectral.md#mechanism-80) |
| `purity_and_riemann_hypothesis` | [61](proof-closure-spectral.md#mechanism-61), [83](proof-closure-geometric-lifts.md#mechanism-83), [100](proof-closure-spectral.md#mechanism-100) |
| `eigenvalue_one_quarter_implies_artin` | [37](proof-closure-spectral.md#mechanism-37), [61](proof-closure-spectral.md#mechanism-61), [82](proof-closure-spectral.md#mechanism-82) |
| `cusp_forms_equiv_irreducible_representations` | [72](proof-closure-geometric-lifts.md#mechanism-72), [73](proof-closure-global-bounds.md#mechanism-73), [80](proof-closure-spectral.md#mechanism-80), [82](proof-closure-spectral.md#mechanism-82) |
| `functoriality_all_representations` | [79](proof-closure-joint-rank.md#mechanism-79), [82](proof-closure-spectral.md#mechanism-82) |
| `galois_to_automorphic` | [61](proof-closure-spectral.md#mechanism-61), [82](proof-closure-spectral.md#mechanism-82), [83](proof-closure-geometric-lifts.md#mechanism-83) |
| `riemann_hypothesis_automorphic_and_sato_tate` | [24](proof-closure-joint-rank.md#mechanism-24), [38](proof-closure-global-bounds.md#mechanism-38), [48](proof-closure-spectral.md#mechanism-48), [61](proof-closure-spectral.md#mechanism-61) |
| `automorphic_to_galois` | [79](proof-closure-joint-rank.md#mechanism-79), [81](proof-closure-geometric-lifts.md#mechanism-81), [82](proof-closure-spectral.md#mechanism-82) |
| `arithmetic_representations_de_rham` | [60](proof-closure-geometric-lifts.md#mechanism-60), [61](proof-closure-spectral.md#mechanism-61), [99](proof-closure-geometric-lifts.md#mechanism-99) |
| `weight_monodromy_theorem` | [61](proof-closure-spectral.md#mechanism-61), [83](proof-closure-geometric-lifts.md#mechanism-83), [101](proof-closure-geometric-lifts.md#mechanism-101) |
| `artin_type_implies_artin` | [61](proof-closure-spectral.md#mechanism-61), [74](proof-closure-geometric-lifts.md#mechanism-74), [89](proof-closure-global-bounds.md#mechanism-89) |
| `weights_zero_one_iff_abelian_varieties` | [77](proof-closure-joint-rank.md#mechanism-77), [78](proof-closure-spectral.md#mechanism-78), [100](proof-closure-spectral.md#mechanism-100) |
| `hasse_weil_smooth_proper` | [59](proof-closure-geometric-lifts.md#mechanism-59), [83](proof-closure-geometric-lifts.md#mechanism-83), [84](proof-closure-spectral.md#mechanism-84) |
| `section_conjecture_theorem` | [47](proof-closure-geometric-lifts.md#mechanism-47), [87](proof-closure-joint-rank.md#mechanism-87) |
| `p_curvature_theorem` | [19](proof-closure-global-bounds.md#mechanism-19), [23](proof-closure-global-bounds.md#mechanism-23) |
| `ramanujan` | [37](proof-closure-spectral.md#mechanism-37), [48](proof-closure-spectral.md#mechanism-48) |
| `riemannForMotives` | [59](proof-closure-geometric-lifts.md#mechanism-59), [61](proof-closure-spectral.md#mechanism-61), [83](proof-closure-geometric-lifts.md#mechanism-83), [84](proof-closure-spectral.md#mechanism-84) |
| `automorphyOfMotives` | [59](proof-closure-geometric-lifts.md#mechanism-59), [82](proof-closure-spectral.md#mechanism-82), [83](proof-closure-geometric-lifts.md#mechanism-83) |
| `grandRiemann` | [24](proof-closure-joint-rank.md#mechanism-24), [38](proof-closure-global-bounds.md#mechanism-38), [48](proof-closure-spectral.md#mechanism-48), [82](proof-closure-spectral.md#mechanism-82) |
| `eigenvalueOneQuarter` | [37](proof-closure-spectral.md#mechanism-37), [61](proof-closure-spectral.md#mechanism-61), [82](proof-closure-spectral.md#mechanism-82) |
| `points_are_zeros_definition` | [76](proof-closure-geometric-lifts.md#mechanism-76) |
| `shtukas_definition` | [77](proof-closure-joint-rank.md#mechanism-77), [78](proof-closure-spectral.md#mechanism-78) |
| `periodRings` | [60](proof-closure-geometric-lifts.md#mechanism-60), [99](proof-closure-geometric-lifts.md#mechanism-99) |
| `arthurForm` | [48](proof-closure-spectral.md#mechanism-48), [79](proof-closure-joint-rank.md#mechanism-79) |
| `genericTempered` | [48](proof-closure-spectral.md#mechanism-48) |

## Additional default build roots

| Build root | Relevant source constructions |
| --- | --- |
| Top | [70](proof-closure-joint-rank.md#mechanism-70) |
| Top2 | [72](proof-closure-geometric-lifts.md#mechanism-72) |
| Top3 | [73](proof-closure-global-bounds.md#mechanism-73) |
| Top4 | [71](proof-closure-global-bounds.md#mechanism-71) |

## GLN library families

| Family | Relevant source constructions |
| --- | --- |
| AbcConjecture | [70](proof-closure-joint-rank.md#mechanism-70), [71](proof-closure-global-bounds.md#mechanism-71) |
| AbelianVarieties | [85](proof-closure-global-bounds.md#mechanism-85) |
| AlgebraicGeometry | [86](proof-closure-geometric-lifts.md#mechanism-86), [101](proof-closure-geometric-lifts.md#mechanism-101) |
| AnabelianGeometry | [47](proof-closure-geometric-lifts.md#mechanism-47), [87](proof-closure-joint-rank.md#mechanism-87) |
| ArtinConjecture | [88](proof-closure-joint-rank.md#mechanism-88), [89](proof-closure-global-bounds.md#mechanism-89) |
| AutomorphicForms | [74](proof-closure-geometric-lifts.md#mechanism-74), [75](proof-closure-joint-rank.md#mechanism-75), [79](proof-closure-joint-rank.md#mechanism-79), [80](proof-closure-spectral.md#mechanism-80), [82](proof-closure-spectral.md#mechanism-82) |
| ForMathlib | [90](proof-closure-joint-rank.md#mechanism-90) |
| Functoriality | [37](proof-closure-spectral.md#mechanism-37), [48](proof-closure-spectral.md#mechanism-48), [79](proof-closure-joint-rank.md#mechanism-79), [82](proof-closure-spectral.md#mechanism-82) |
| GaussianModel | [38](proof-closure-global-bounds.md#mechanism-38), [48](proof-closure-spectral.md#mechanism-48), [72](proof-closure-geometric-lifts.md#mechanism-72), [73](proof-closure-global-bounds.md#mechanism-73), [76](proof-closure-geometric-lifts.md#mechanism-76) |
| Motives | [59](proof-closure-geometric-lifts.md#mechanism-59), [77](proof-closure-joint-rank.md#mechanism-77), [78](proof-closure-spectral.md#mechanism-78), [83](proof-closure-geometric-lifts.md#mechanism-83), [84](proof-closure-spectral.md#mechanism-84), [100](proof-closure-spectral.md#mechanism-100) |
| PadicHodgeTheory | [60](proof-closure-geometric-lifts.md#mechanism-60), [99](proof-closure-geometric-lifts.md#mechanism-99) |
| PCurvature | [19](proof-closure-global-bounds.md#mechanism-19), [23](proof-closure-global-bounds.md#mechanism-23) |
| Reciprocity | [61](proof-closure-spectral.md#mechanism-61), [81](proof-closure-geometric-lifts.md#mechanism-81), [82](proof-closure-spectral.md#mechanism-82), [89](proof-closure-global-bounds.md#mechanism-89) |
| Results | [24](proof-closure-joint-rank.md#mechanism-24), [59](proof-closure-geometric-lifts.md#mechanism-59), [61](proof-closure-spectral.md#mechanism-61), [74](proof-closure-geometric-lifts.md#mechanism-74), [75](proof-closure-joint-rank.md#mechanism-75), [79](proof-closure-joint-rank.md#mechanism-79), [80](proof-closure-spectral.md#mechanism-80), [81](proof-closure-geometric-lifts.md#mechanism-81), [82](proof-closure-spectral.md#mechanism-82), [83](proof-closure-geometric-lifts.md#mechanism-83), [84](proof-closure-spectral.md#mechanism-84), [99](proof-closure-geometric-lifts.md#mechanism-99), [100](proof-closure-spectral.md#mechanism-100), [101](proof-closure-geometric-lifts.md#mechanism-101) |
| ZilberPink | [91](proof-closure-global-bounds.md#mechanism-91), [92](proof-closure-joint-rank.md#mechanism-92) |

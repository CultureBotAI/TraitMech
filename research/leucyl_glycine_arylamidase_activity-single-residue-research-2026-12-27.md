# Can separate leucine and glycine tests predict the Leu-Gly result?

[Na and colleagues](https://doi.org/10.1371/journal.pone.0251791) report different Leu-Gly readings for strains that gave identical results in both single-residue tests. The distinction is easy to miss because Table 1 puts results that varied among strains in the body of the table and uniform results in a footnote.

| Test in Table 1 | Positive columns | Negative columns | Where to look |
| --- | --- | --- | --- |
| Leucyl glycine arylamidase | 1, 2, 5 | 3, 4 | Individual row |
| Leucine arylamidase | None | All five | Shared negative results |
| Glycine arylamidase | None | All five | Shared negative results |

The table has a separate symbol for tests the authors did not determine. The two negative results for each strain are explicit. The description of *Pseudoprevotella muciniphila* confirms all three signs for E39ᵀ, the first column. KCTC 15717 and JCM 32621 identify deposits of that same type strain. The [trait record](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) uses the species identifier and retains E39 in the example.

## What about strains that gave three positive results?

[Srinivasan and colleagues](https://doi.org/10.1099/ijsem.0.006017) report five positive results in each of the three rows in the API Rapid 32A section of Table 3. The first two columns belong to *Amygdalobacter indicium*. The later leucine row belongs to a different panel, API ZYM. The glutamyl glutamic acid row is also distinct. Its last column is negative even though the Leu-Gly result there is positive.

The contrast within the first paper answers the prediction question on its own. The second paper shows that a positive Leu-Gly result can also accompany two positive single-residue tests. Comparing the signs requires no assumption that the studies used identical detection thresholds.

## What would distinguish the cleavage routes?

Cleavage next to the reporter could release intact Leu-Gly. Removal of leucine first would leave a glycine arylamide. A separate glycine test does not track that molecule during turnover of the combined substrate. The panel results cannot identify which route occurred or how many enzymes contributed.

The [yeast comparison](leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md) explains why the products identified for a different substrate cannot settle this question. The [source inventory](leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json) records the column checks and the limits of the protein assignment.

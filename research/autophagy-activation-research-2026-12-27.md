# What activates the lipase that opens autophagic bodies in yeast?

[Kagohashi and colleagues](https://doi.org/10.1083/jcb.202306120) found that the yeast lipase Atg15 needs both vacuolar proteases, Pep4 and Prb1, for detectable activity. The [autophagy graph](../data/traits/physiology/autophagy.yaml) now distinguishes the effect of losing each protease from the evidence that Atg15 itself undergoes processing.

## Which experiment separates the two proteases?

In Figure 1F, the authors measured the products of phospholipid hydrolysis in vacuolar fractions. Figure S1E shows Pho8, a vacuolar marker, for the same comparisons. The lane labels and Table S1 give the following assignments.

| Figure 1F | Stock | Comparison | Products detected |
| --- | --- | --- | --- |
| 2–4 | X2180-1B | Wild type | Yes |
| 5–7 | ScYO517 | Lacks Prb1 | No |
| 8–10 | MMY110 | Lacks Pep4 | No |
| 11–13 | SMY311 | Lacks both | No |

The two single mutants distinguish the requirements for Pep4 and Prb1. The double mutant alone could not do so. Figure 1C and E connect the measured activity to Atg15. Pep4 may act through another protease, including Prb1. The graph therefore connects both proteins to the observed lipase activity without assigning either a direct cut in Atg15.

## Why distinguish localization from activation?

In Figure 3, a tagged version of the luminal region of Atg15 surrounds autophagic bodies in KYY147, which lacks both proteases. In Figure 2G the corresponding untagged region supports lipase activity in KYY201, which retains both proteases. The assay detected no activity in KYY185, which lacks both. Table S2 distinguishes the tagged and untagged constructs. The authors compared related preparations. They did not track the activity of individual molecules seen in the images.

The protein bands add evidence for processing. In Figure 2B the tagged proteins migrate differently even after removal of glycans. The figure and Figure S2D label the control WT. Their captions and Table S1 instead indicate SMY476, a strain lacking chromosomal ATG15 and carrying tagged Atg15 on a plasmid. Its comparison strain is SMY485. Both lack APE1. Neither is the wild type from Figure 1F. Figure 4F independently shows several processed forms of internally tagged Atg15 in the active preparation. The data support a maturation step and leave the active fragment and cleavage sites open.

## What does opening the membrane establish?

The [earlier review](autophagy-causal-research-2026-12-13.md) describes how opening an autophagic body exposes its contents to a protease. Hydrolysis of membrane lipids and digestion of the enclosed material are separate events. In particular, none of the lipid measurements demonstrates [breakdown of glycogen in the vacuole](../data/traits/physiology/autophagic_glycogen_degradation.yaml).

The [source inventory](autophagy-activation-sources-2026-12-27.json) records the passages, figures, strain assignments and archived reference entries. The yeast reference proteome belongs to S288c. The panel assignments come from the study of X2180-1B and its derivatives.

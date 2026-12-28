# Which yeast enzyme released the chromophore?

Tisljar and Wolf named the activity **yscXVI**. They followed the release of 4-nitroaniline from a cystinyl reporter. One question for the [trait record](../data/traits/physiology/cystine_arylamidase_activity.yaml) is whether the purified enzyme can be assigned to [Ape1](https://www.uniprot.org/uniprotkb/P14904/entry), a yeast aminopeptidase also called yscI.

## What was in the active peak?

[Section 3.1 and Figure 3](https://doi.org/10.1016/0014-5793%2893%2981566-I) distinguish two size estimates.

| Observation | Apparent mass | What was measured |
| --- | --- | --- |
| Reducing SDS-PAGE | 45 kDa | The authors report one protein band. The archived reproduction of Figure 2 is too dark to check that band independently. |
| Gel filtration | 52 kDa | The protein and activity peaks coincide. The authors give the estimate in the text. |

In Figure 3 the two maxima lie between the two larger calibration arrows, close to the 45 kDa arrow. The figure labels the larger marker 68 kDa and section 2.7 says 67 kDa. Either value places the peak within the same interval. The marker at 45 kDa in this plot is a calibration standard. The paper reports the 45 kDa band separately.

## Why a subunit mass cannot identify yscXVI

The archived UniProtKB entry P14904 describes the mature Ape1 chain as about 50 kDa. Its subunit annotation says that twelve chains remain together in the mature complex. Comparing the gel filtration estimate with the mass of a single chain would overlook that assembly. The experiment gives an apparent size and cannot resolve the composition of the peak by itself.

The [earlier review](cystine_arylamidase_activity-yscxvi-research-2026-12-26.md) distinguishes FABYSD-17C, the source of the purified material, from the separate yscII control. P14904 comes from S288C. No direct sequence evidence connects that entry to yscXVI.

## How far does the mechanism go?

In Table III the signal falls from 100 to 4 after chelation. It returns to 114, 79 or 118 when the investigators supply manganese, zinc or cobalt after dialysis. These comparisons support metal dependence. They leave the native ion open. In Table IV the number 100 has a different meaning. It is the reference rate for the cystinyl reporter among the substrates tested.

The [five proposed edges](cystine_arylamidase_activity-yeast-assembly-sources-2026-12-28.json) connect the enzyme, metal requirement, reporter, released amine and phenotype through arylamide hydrolysis. The proposal passed the structural and evidence checks on an isolated copy. Protein coverage remains open because the study identifies an activity without establishing its sequence. The [separate bacterial proposal](cystine_arylamidase_activity-first-cleavage-research-2026-12-27.md) has a sequence candidate with different limitations. Neither proposal identifies the enzyme behind a diagnostic test in another organism.

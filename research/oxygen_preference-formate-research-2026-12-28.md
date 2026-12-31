# Does formate in the medium mean that oxygen was absent?

No. [Metcalfe and colleagues](https://doi.org/10.1099/mic.0.001167) observed *Escherichia coli* MG1655 consuming oxygen in a closed vessel that initially held air. In Figure 5, formate accumulated to about 3 mmol and then declined. The reported 8 mmol of oxygen consumption covers the experiment. It cannot tell us the oxygen concentration near individual cells when formate production peaked.

The Figure 5 caption divides the record into net release, net consumption and depletion. The text puts the end of the first phase at eight hours but describes accumulation over nine hours. Neither reading justifies a precise time for a metabolic switch. An endpoint after depletion would miss the earlier release.

## Which observation establishes oxygen preference?

The [record](../data/traits/environment/oxygen_preference.yaml) separates several questions that often arise together. [Jensen and Ussery](https://doi.org/10.12688/f1000research.2-184.v1) distinguish growth in oxygen from the use of oxygen for respiration. Their prediction study groups two kinds of anaerobes together. The distinction still matters for the biology.

* [*Lactovum miscens* anNAG3](https://doi.org/10.1016/j.resmic.2004.06.006) tolerated oxygen during growth without significant oxygen uptake. Its fermentation products suggested a route through pyruvate, but the study abstract does not identify a particular enzyme by assay.
* [*Galenea microaerophila* P2D](https://doi.org/10.1099/ijs.0.040808-0) used oxygen as the sole terminal acceptor. The authors describe it as strictly microaerophilic. A single oxygen level would be insufficient to establish the upper growth limit.
* [*E. coli*](https://pubmed.ncbi.nlm.nih.gov/7747938/) can respire oxygen and can grow without it through fermentation or respiration with other electron acceptors. The [earlier oscillation study](https://doi.org/10.1111/1751-7915.70051) addresses the consequences of a changing environment. Changes in biomass during oscillations cannot establish each of these routes.

[Survival during anoxia](https://doi.org/10.1111/mmi.70071) can occur without growth. The [earlier synthesis](traits/environment/oxygen_preference-deep-research-falcon.md) discusses stress defenses. Antioxidant activity alone does not tell us whether a population grew during exposure.

## What the lyase assay establishes

[Knappe et al.](https://doi.org/10.1111/j.1432-1033.1969.tb00775.x) separated the active lyase from its activation system in K-12 extracts. Air prolonged the lag before the reaction began (p. 319). The result applies to the combined preparation. It does not locate the effect on a particular component.

Pyruvate disappearance tracked formate formation (p. 324). The dependence on coenzyme A and phosphate acetyltransferase supports acetyl-CoA as the initial two-carbon product. The assay recovered only about 0.7 mol of acetyl-CoA plus acetyl phosphate per mole of formate (p. 322). The current [PflB reference](https://www.uniprot.org/uniprotkb/P09373/entry) identifies the K-12 protein family. It cannot establish the exact sequence in the historical preparation. [GO:0008861](https://www.ebi.ac.uk/QuickGO/term/GO:0008861) writes the reaction in reverse order.

## How closely do the products balance?

One cleavage releases one formate and one acetyl-CoA. If all acetyl groups went to acetate or ethanol and all three products remained in the medium, the molar yield of formate would equal the sum of the other two yields. These comparisons use reported anaerobic means in moles per mole of sugar.

| Study and sugar | Formate | Acetate | Ethanol | Acetate plus ethanol | Formate minus sum |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gonzalez, glucose | 1.25 | 0.56 | 0.61 | 1.17 | +0.08 |
| Gonzalez, xylose | 1.00 | 0.51 | 0.56 | 1.07 | −0.07 |
| Schütze, glucose | 1.03 | 0.69 | 0.59 | 1.28 | −0.25 |

[Gonzalez et al., Table 1](https://doi.org/10.1016/j.ymben.2016.11.003) also report acetate during aerobic growth on both sugars. Dashes occupy the aerobic formate and ethanol cells. The Methods name BW21135. The authors controlled pH for the anaerobic comparison. They infer that the lyase supplied most acetyl-CoA without oxygen and that pyruvate dehydrogenase predominated with oxygen. That conclusion comes from flux analysis. Net product yields alone cannot identify the enzyme.

[Schütze et al., Tables 2 and 3](https://doi.org/10.3389/fmicb.2020.00233) report growth rates of 0.43 and 0.75 per hour for MG1655 without and with oxygen, respectively. The [acetate pathway](facultatively_anaerobic-acetate-research-2026-12-28.md) generates ATP and contributes to anaerobic growth. For the derivative KBM1084 the text describes no detectable lyase activity in a qualitative test and calls product formation undetectable. Table 2 gives small positive yields, including 0.10 ± 0.04 for formate. The test and the product measurement answer different questions. The discrepancy in the product description remains open.

The differences above are arithmetic contrasts. Substrate allocation, product consumption and measurement uncertainty all affect them. They give neither a statistical test nor an estimate of unmeasured flux. The [source inventory](oxygen_preference-formate-sources-2026-12-28.json) retains the table values and the decisions on the eleven earlier edges.

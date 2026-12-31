# Do prey nuclei stay paired with plastids?

[Jacobs and colleagues](https://doi.org/10.1093/ismejo/wrag204) observed prey nuclei close to plastids after *Mesodinium chamaeleon* fed on *Storeatula major*. They propose that the nucleus and plastid stay together as a unit. The images support close association. The counts leave exact pairing unresolved.

## Day 2 across [Figure S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13592161.1/supplementary_material_wrag204.zip)

| Panel | Reading | Implication if the panels cover the same four hosts |
|---|---|---|
| A | About 4.75 prey nuclei per host, n = 4 | The four hosts would contain 19 prey nuclei. |
| B | The upper red point lies near seven distinguishable plastids and eight prey nuclei. | Even with a close fit across the study (R² = 0.966), individual counts can differ. |
| C | The four red marks lie near 3, 4, 4 and 7 plastids. | Their nearest integers sum to 18 plastids. |

I checked the original PNG and used the legend colour to distinguish day 2 from day 1. I fitted each axis to its tick marks at three positions or darkness thresholds. For the upper red mark in B, the centre of the solid colour falls at about 7.07 plastids and 8.14 prey nuclei. Allowing an additional shift of 0.20 count units in either direction across the coloured region leaves the same nearest integers. This is a sensitivity check. The plotting offsets are unknown. Coloured regions can merge where symbols overlap or split where the fitted line crosses a symbol.

A difference of one in the inferred totals could reflect which plastids were distinguishable in an image. The comparison cannot establish that a cell carried an unpaired nucleus. Equal numbers would also be insufficient to show that each pair passed intact into a daughter cell.

## What does the error bar represent?

The caption describes standard errors. In panel A the upper and lower ends of the day 2 bar lie about 2.17 nuclei from the mean. Shifting the bar top and either cap independently by two pixels gives a range of about 2.13 to 2.22.

Suppose the four counts total 19 and include the visible nuclear levels of three and eight in panel B. The two remaining counts sum to eight. Their most unequal possible split is zero and eight, even allowing a host without a nucleus. For 0, 3, 8 and 8 the sample standard deviation divided by the square root of four is **1.97**. Every other split gives a smaller standard error.

If the point near four nuclei also belongs to that sample, the implied counts are 3, 4, 4 and 8. The resulting standard error is about 1.11. Multiplying by 1.96 would give the observed half-length. This agreement cannot establish how the authors drew the bar. A different set of cells, a different error calculation or different plotting positions could change the comparison.

The [previous dilution calculation](karyoklepty-dilution-research-2026-12-28.md) compares days 4 and 7 using the displayed bar ends. The day 2 check gives a reason to retain that comparison only as a sensitivity check. It provides no basis for rescaling any other day.

The [source inventory](karyoklepty-pairing-sources-2026-12-28.json) records the readings, calibrations and all five possible splits. The paper points to [a separate dataset](https://doi.org/10.5281/zenodo.21112941) for physiological data and analysis scripts. I could not verify the plotting code or individual counts. The microscopy and RNA measurements came from separate experiments. A physical account of [karyoklepty](../data/traits/physiology/karyoklepty.yaml) still needs evidence explaining why the prey nucleus persists and how the host uses it.

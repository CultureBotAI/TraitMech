# When does yeast proteaphagy depend on Atg11?

A yeast cell lacking Atg11 can still degrade proteasome cargo. That observation once counted against a role for this scaffold. A later study asked a different question. What accounts for the small amount of turnover left when the cell lacks Atg17?

## Follow the regulatory subunit

[Waite et al. (2016)](https://doi.org/10.1074/jbc.M115.699124) followed Rpn1, a subunit of the proteasome regulatory particle. Degradation of the tagged protein releases GFP. The lower band in Figure 3C is particularly informative at the last time point.

| Strain in Table 1 | Protein missing | Free GFP after nitrogen starvation |
| --- | --- | --- |
| sJR882 | Atg17 | Faint band at 24 hours |
| sJR900 | Atg11 | Clear band by 24 hours |

The first two groups of lanes in panel C carry those labels in that order. The lower strip shows the Pgk1 loading control. Panel D follows β5, a core subunit. It cannot answer what happened to Rpn1. A [later tag comparison](https://doi.org/10.1038/s41598-020-75126-1) also showed that tagging β5 can alter where proteasomes accumulate.

The two other controls separate delivery from degradation. When vacuolar proteolysis was impaired, vacuolar fluorescence persisted while much less free GFP accumulated (Figure 2A and C). Loss of Atg7 impaired both readouts (Figure 3A and B). These comparisons support the interpretation of the reporter. They do not locate every particle in the strains shown in Figure 3C.

## The decisive comparison

[Waite et al. (2022)](https://doi.org/10.1016/j.jbc.2021.101494) compared wild type, both single deletions and the double deletion. In cells lacking Atg17, removing Atg11 eliminated the remaining Rpn1 processing signal during nitrogen starvation. Figure 4A represents three independent experiments. The result here comes from the article text and caption. The image and individual measurements were unavailable for this review.

The authors report a different result with rapamycin. Without Atg17 they could no longer detect free GFP even when Atg11 was present. That comparison has too little signal to establish whether a small Atg11 contribution persists.

The [proteaphagy record](../data/traits/physiology/proteaphagy.yaml) therefore gives the Atg11 result its own graph. It does not identify a receptor or demonstrate direct binding to a proteasome. The [source inventory](proteaphagy-scaffold-sources-2026-12-27.json) separates the S288c protein reference from the experimental strains and records which panels were checked visually.

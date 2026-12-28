# Where is Mdl1p when a mucocyst docks?

[Kuppannan et al.](https://doi.org/10.1371/journal.pgen.1010194) found tagged Mdl1p near the end of a mucocyst that faces the cell surface in *Tetrahymena thermophila*. In Figure 3H, some undocked mucocysts in MN173 also show a signal at one end. The authors selected favorable orientations. These images support localization without prior docking. They leave the time of arrival open.

## Which cells contributed to Figure S3B?

The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9159632/) and its Figure S3 caption identify the second group as **MN173**. Cell A11 on sheet S3 of S1 Dataset says **MN175**. S1 Table lists those two names separately. The distinction matters. The authors describe undocked mucocysts in MN173 and peripheral mucocysts with inefficient secretion in MN175.

I compared the fraction of Mdl1p spots overlapping a Grl spot with the authors’ comparison after random placement within each cell. I gave each listed cell equal weight. The four means agree with the centers of the plotted error bars to within half a pixel on an axis spanning 1,429 pixels.

| Panel | Workbook rows | Column | Mean | Standard error from rows | Plotted half width |
| --- | --- | --- | ---: | ---: | ---: |
| A | 4–9 | Observed | 0.9244 | 0.0196 | 0.0196 |
| A | 4–9 | Random | 0.1578 | 0.0213 | 0.0213 |
| B | 13–19 | Observed | 0.7500 | 0.0378 | 0.0409 |
| B | 13–19 | Random | 0.2383 | 0.0171 | 0.0184 |

The caption gives six cells for A and describes B by reference to A. The workbook has six rows for A and seven for B. Omitting any one row in B moves the recalculated means at least 2.68 pixels from the plotted centers. All seven rows together put both means within 0.22 pixels.

For each column I divided the sample standard deviation by the square root of the row count to calculate the standard error. In B, dividing the seven-row standard deviation by the square root of six instead reproduces both plotted half widths within 0.17 pixels. That numerical fit cannot establish how the authors calculated the bars or resolve the strain label. The [source inventory](mucocyst_discharge-fusion-sources-2026-12-28.json) gives the axis calibration, workbook ranges and per-column checks.

The [graph](../data/traits/physiology/mucocyst_discharge.yaml) therefore uses Figure 3 for location. In panel D the marker is Grl3p. Panel H identifies MN173 and uses Grt1p. The overlap in S3 measures a different quantity from the [offsets in Figure 3](mucocyst_discharge-expansion-research-2026-12-27.md) or the fraction of signal at the cell periphery in Figure 1.

## What establishes membrane fusion?

[Satir, Schooley and Satir](https://pubmed.ncbi.nlm.nih.gov/4629881/) reconstructed how the mucocyst and plasma membranes join during release in cells they called *Tetrahymena pyriformis*. Their abstract describes an opening with a continuous membrane around its lip. Fixation triggered some events. This structural evidence complements the bulk secretion measurements in *T. thermophila*. Neither study identifies Mdl1p as the molecule that joins the membranes.

[GO:0036000](https://amigo.geneontology.org/amigo/term/GO:0036000) identifies a ciliate mucocyst. [GO:0061025](https://amigo.geneontology.org/amigo/term/GO:0061025) identifies membrane fusion. The graph keeps docking as a cellular event. Assigning the molecular function of directly binding two membranes would require additional evidence. Historical use of the name mucocyst for a [kinetocyst](../data/traits/physiology/kinetocyst_discharge.yaml) and evidence of membrane continuity during [haptocyst discharge](../data/traits/physiology/haptocyst_discharge.yaml) do not establish the same protein mechanism in those organelles.

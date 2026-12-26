# What does the yeast Leu-Gly measurement identify?

[Watanabe and colleagues](https://doi.org/10.1248/cpb.38.246) observed Leu-Gly reporter turnover in a partially purified preparation from *Saccharomyces cerevisiae* IFO 1466. The assay paragraph on page 246 names Arg-Arg. Table III on page 247 reports a broader comparison. The [trait record](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) now keeps those statements separate.

## The first residue matters in this comparison

| Reporter in Table III | Relative activity |
| --- | ---: |
| Arg-Arg-βNA | 100% |
| Ala-Ala-βNA | 45.2% |
| Leu-Gly-βNA | 30.8% |
| Gly-Gly-βNA | 0% |

The last two substrates share a terminal glycine attached to the same reporter. They differ in the first amino acid. The preparation gave different readings for the two. The 30.8% value compares activity with that on Arg-Arg. It cannot tell us what fraction of the Leu-Gly substrate was consumed.

Table I follows Arg-Arg and the single-residue Arg reporter during purification. The authors report detecting intact Arg-Arg in the product check. They give no analogous check for released Leu-Gly. The distinction matters because the same chromophore can be released after either one cleavage or successive cleavages.

## Read the protein column on the reaction row

The [BRENDA page](https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4) names Q08225 in its title. The Leu-Gly row has a dash in the UniProt column. Its reference 586911 points back to Watanabe. The product list on that row supplies no second observation of intact Leu-Gly.

The six rows with Q08225 cite references 707596 and 732012 and concern other reporters. The [sequence entry](https://www.uniprot.org/uniprotkb/Q08225/entry) identifies the YOL057W product in S288c. The [BY4741 study](https://doi.org/10.5562/cca2107) reports Arg-Arg kinetics. The [dissertation](https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf) reports relative activity on four substrates on page 71, none of them Leu-Gly. The [earlier comparison](leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.md) explains which measurements overlap.

## Two other ways to misread a substrate name

[CHEBI:90741](https://www.ebi.ac.uk/chebi/CHEBI:90741) shows a free amino group on leucine. The [survey table in the PepN thesis](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=miami1143229893&disposition=inline) includes Cbz-Leu-Leu-GlyβNA. Its extra leucine and blocked amino terminus make it a different substrate.

In the [historical panel](https://doi.org/10.1007/BF00429320), the substrate column in Table 2 identifies a leucyl-glycyl reporter in row 37. Table 4 omits that column. Footnote b allows either sign for a uniform response, so the omission gives no positive or negative score. The [source inventory](leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json) records the page checks and the limits of the separate diagnostic reports.

# Growth with and without oxygen in the same strain

The [trait record](../data/traits/environment/facultatively_anaerobic.yaml) describes growth in both settings. A [classification of bacterial oxygen requirements](https://doi.org/10.12688/f1000research.2-184.v1) also asks whether the organism can respire oxygen. This matters because an aerotolerant organism can grow in air by fermentation. A [review of regulation in Escherichia coli](https://pubmed.ncbi.nlm.nih.gov/7747938/) describes aerobic respiration and two alternatives without oxygen. The bacterium can ferment or respire an acceptor such as nitrate or fumarate.

## What changed when the acetate pathway was impaired?

[Schütze and colleagues](https://doi.org/10.3389/fmicb.2020.00233) compared *E. coli* MG1655 and three derivatives on glucose. Table 1 identifies the strains. Tables 3 and 2 give the aerobic and anaerobic growth rates, respectively. The last column compares each anaerobic rate to the parent's rate using the published point estimates.

| Strain | Enzyme absent | With oxygen (h⁻¹) | Without oxygen (h⁻¹) | Reduction without oxygen |
| --- | --- | ---: | ---: | ---: |
| MG1655 | Neither | 0.75 ± 0.01 | 0.43 ± 0.01 | Reference |
| KBM1081 | AckA | 0.63 ± 0.06 | 0.17 ± 0.03 | 60.5% |
| KBM1082 | Pta | 0.68 ± 0.06 | 0.27 ± 0.03 | 37.2% |
| KBM1084 | Both | 0.68 ± 0.07 | 0.28 ± 0.01 | 34.9% |

All four strains grew in both settings. With oxygen the corresponding reductions were 16.0%, 9.3% and 9.3%. These descriptive contrasts do not test a statistical interaction. Biomass yields were similar with oxygen (0.40–0.41 g/g). Without oxygen the derivatives yielded 0.08–0.09 g/g compared with 0.14 g/g for MG1655. The Results report recovery of growth and acetate production after complementation. This review did not inspect Supplementary Table 2 independently.

[Pta](https://www.uniprot.org/uniprotkb/P0A9M8/entry) forms acetyl phosphate from acetyl-CoA and phosphate. [AckA](https://www.uniprot.org/uniprotkb/P0A6A3/entry) transfers phosphate to ADP to make ATP and acetate. The archived AckA entry writes this reversible reaction in the other direction. Its InterPro family includes propionate kinases, so the protein retains a specific reviewed label. Both entries describe K-12 (NCBITaxon:83333), the parent of MG1655 (NCBITaxon:511145). The record preserves that distinction.

The slowest anaerobic strain, KBM1081, still yielded 0.25 mol acetate per mol glucose, compared with 0.02 for KBM1082 and 0.03 for KBM1084. Residual acetate production therefore gives a poor ranking of growth. The authors measured 5.2, 2.8 and 4.2 μmol ATP per gram dry cell weight for MG1655, KBM1081 and KBM1084 respectively. That paragraph gives no value for KBM1082. Cellular ATP content cannot quantify the rate of ATP synthesis or isolate effects of acetyl phosphate accumulation. The graph attributes a contribution to growth rate without making either enzyme a prerequisite for the phenotype.

## A second paired observation

The [description of JW/VK-KG4](https://pubmed.ncbi.nlm.nih.gov/16142505/) reports doubling times on glucose of 34 minutes with oxygen and 40 minutes without it. The abstract reports fermentation without oxygen and lactate in both conditions. It identifies the strain as DSM 14988. A [taxonomic reassessment](https://pubmed.ncbi.nlm.nih.gov/36087143/) placed *Anoxybacillus kamchatkensis* under *A. ayderensis*. The reported times belong to DSM 14988 and cannot be assigned to strain AB04 by synonymy.

The [earlier synthesis](traits/environment/facultatively_anaerobic-deep-research-falcon.md) proposes a regulatory model involving FNR and ArcB–ArcA. The review supports their role in *E. coli*. The paired comparisons leave individual regulatory steps unresolved. The [source inventory](facultatively_anaerobic-acetate-sources-2026-12-28.json) records what happened to all eight prior edges, including four without excerpts, and the earlier citations and examples.

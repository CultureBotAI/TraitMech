# What does extreme halophily tell us about growth?

[METPO](https://w3id.org/metpo/releases/2026-06-12/metpo.owl) describes an optimum typically at 15–30% NaCl or higher and an approximate lower limit of 12%. The [archaeal review](https://pubmed.ncbi.nlm.nih.gov/21340748/) uses a broader definition based on an optimum of at least 1.7 M sodium. The [record](../data/traits/environment/extremely_halophilic.yaml) follows METPO and its direct parent, [halophilic](../data/traits/environment/halophilic.yaml).

## What each growth study establishes

| Organism | Observation | What remains open |
| --- | --- | --- |
| [*Halostella salina* CBA1114](https://pubmed.ncbi.nlm.nih.gov/27118259/) | Growth from 15% to 30% NaCl by weight per volume, best at 20%. Magnesium was also required. | The abstract gives no pair of concentrations bracketing the lower threshold. |
| [*Halobacterium salinarum* NRC-1](https://pubmed.ncbi.nlm.nih.gov/36557695/) | Optimum at 4.3 M NaCl. Relative to that condition, 2.6 M exposed differences at 283 loci. | The study compares transcript levels at two concentrations. The minimum for growth remains open. |
| [*H. salinarum* on complex media](https://pubmed.ncbi.nlm.nih.gov/10721487/) | The reported range for multiplication was 2.5–5.2 M salt. | The abstract gives no strain designation for that range. |

Using [58.44 g/mol](https://pubchem.ncbi.nlm.nih.gov/compound/5234), the NRC-1 optimum corresponds to 251.292 g/L or about 25.13% NaCl by weight per volume. This conversion applies to NaCl. It cannot convert total sodium in a mixed medium into added NaCl.

Two other observations address different questions. In a [salt field study](https://pubmed.ncbi.nlm.nih.gov/17346353/), about 20–34% of cells of two isolates related to *Haladaptatus* remained viable after nine days in 0.5% seawater salts. Survival after dilution leaves the lower growth limit open. The [cytochrome study](https://pubmed.ncbi.nlm.nih.gov/11790755/) describes *Haloferax volcanii* as extremely halophilic, without a growth range in its abstract.

## Potassium and glycine betaine increased together

[*H. salinarum* accumulates potassium chloride](https://pubmed.ncbi.nlm.nih.gov/29529204/). [Oren’s review](https://pubmed.ncbi.nlm.nih.gov/18412960/) explains the need for proteins to retain their structure and activity at high salt. The evidence for a bacterial comparison comes from [Xing et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11107154/), who examined *Natranaerobius thermophilus* DSM 18059. The [original description](https://pubmed.ncbi.nlm.nih.gov/17978210/) gives an optimum of 3.3–3.9 M total sodium with 1.7–2.3 M added NaCl. The table below therefore keeps the sodium scale.

| External sodium (M) | Intracellular potassium (mM) | Intracellular glycine betaine (mM) | Relative abundance of TrkH (Nther_0255) |
| ---: | ---: | ---: | ---: |
| 2.5 | 227.2 | 52.7 | Reference |
| 3.1 | 240.2 | 279.7 | 1.81 |
| 3.7 | 389.0 | 448.0 | 1.23 |
| 4.3 | 440.2 | 893.1 | 1.18 |

The text accompanying Figure 8 gives the two intracellular concentrations. Potassium exceeded betaine at 2.5 M external sodium. Betaine exceeded potassium at the three higher levels. The Figure 8 caption says 28 hours for all four groups. The growth section identifies 36 hours as the optimal harvest time at 4.3 M. It remains unclear how the solute samples relate to that schedule.

The protein ratios in Table 2 use 2.5 M as the reference. TrkH showed its largest increase at 3.1 M, while intracellular potassium peaked at 4.3 M. At 4.3 M the three NhaC ratios were 0.88, 3.22 and 1.13 for Nther_2649, Nther_2723 and Nther_0921 respectively. These comparisons cannot identify the flux through each transporter.

For the proteins more abundant at each higher salinity, Figure 9 reports median predicted isoelectric points of 5.20, 4.98 and 4.95 in order of increasing sodium. Each median describes a set of proteins. The study discusses a possible link to protein solubility, which these comparisons leave unmeasured.

The [source inventory](extremely_halophilic-salt-sources-2026-12-28.json) gives the locations of 30 excerpts, the basis of the measurements and the disposition of all eleven earlier edges. Both graphs describe the evidence for a classification and its biological context. The molecular basis of the growth limits remains open.

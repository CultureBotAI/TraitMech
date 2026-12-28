# How much salt gives the best growth?

The [METPO definition](https://w3id.org/metpo/releases/2026-06-12/metpo.owl) puts the NaCl optimum for slight halophily between 0.3 and 0.8 M. The parent class, [halophilic](../data/traits/environment/halophilic.yaml), refers to a salt requirement. Two bacteria show why the distinction matters. Both grew at zero added NaCl and grew best with some NaCl.

## Three descriptions of slight halophily

| Isolate | Reported NaCl interval for growth | Reported NaCl optimum | Optimum in molar units |
| --- | --- | --- | --- |
| [*Methanohalophilus levihalophilus* GTA13](https://pubmed.ncbi.nlm.nih.gov/24670897/) | 0.2–1.3 M | 0.35–0.40 M | 0.35–0.40 M as reported |
| [*Yaniella soli* JSM 070026](https://pubmed.ncbi.nlm.nih.gov/20461464/) | 0–20% | 2–4% | About 0.342–0.684 M |
| [*Paraliobacillus ryukyuensis* O15-7](https://pubmed.ncbi.nlm.nih.gov/12501437/) | 0–22% | 0.75–3.0% | About 0.128–0.513 M |

The percentages are mass per volume. Each percentage point represents 10 g per litre. Dividing grams per litre by [58.44 g per mole of NaCl](https://pubchem.ncbi.nlm.nih.gov/compound/5234) gives molarity. The calculations retain extra digits for comparison and imply no additional measurement precision.

The first two optima fall inside the METPO interval. The third overlaps it. The authors call O15-7 both slightly halophilic and extremely halotolerant. The upper limit of 22% helps explain the second description. It tells us little about the concentration at which growth was best.

## What the different salts tell us

GTA13 required sodium and magnesium. The authors give 15–50 mM magnesium chloride alongside the NaCl optimum. For JSM 070026, they report a separate potassium chloride optimum of 2–5% by weight per volume. Percentages for these salts cannot be compared as equal molar doses.

A [comparison of anions in *Halobacillus halophilus*](https://pubmed.ncbi.nlm.nih.gov/9758804/) found that bromide could replace chloride for growth. A separate measurement concerned chloride uptake. These results illustrate why a growth range for NaCl cannot identify a transporter. [Oren](https://pubmed.ncbi.nlm.nih.gov/18412960/) also describes large differences in salt requirements among relatives.

## What changed with the electron acceptor?

[The study of *Halomonas campisalis*](https://pubmed.ncbi.nlm.nih.gov/17651393/) reports two NaCl optima. Aerobic growth was best at 20 g per litre and denitrifying growth at 30 g per litre, approximately 0.342 and 0.513 M respectively. The authors describe this organism as a haloalkaliphile. The values serve as a comparison with the interval for slight halophily.

Ectoine production was **lower** with nitrate than with oxygen as the terminal electron acceptor, even though the NaCl optimum was higher. The authors also report variation with salinity and growth rate. The maximum of 500 mM refers to ectoine inside the cells. The external NaCl optimum and the intracellular solute concentration describe different measurements.

[A review of osmotic adjustment](https://pubmed.ncbi.nlm.nih.gov/29529204/) explains how organic solutes contribute to osmotic balance. [The work on *Halomonas elongata* DSM 2581](https://pubmed.ncbi.nlm.nih.gov/20849449/) documents ectoine synthesis. These sources leave open how the three example strains achieve their optima.

The [source inventory](slightly_halophilic-growth-sources-2026-12-28.json) records the 28 excerpts, unit conversions, species checks and decisions on all nine previous edges. The scientific checks used archived abstracts.
